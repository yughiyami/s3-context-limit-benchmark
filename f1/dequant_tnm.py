"""Phase F1 / T1: rebuild a trainable PyTorch model from an Oído int8 .tnm file.

Oído publishes its Spanish model only as int8 (oido_es.tnm). This reads the TNM1 blob written by
oido/train/export_nemo.py backwards and produces what oido/train/train_nemo_stream.py needs:

  <out>/state_dict_plain.pt   NeMo-named weights (defines the architecture; --nemo <out>)
  <out>/tokenizer.model       copy of the model's tokenizer
  <out>/init.pt               {"model": NemoSmall state dict, "norm_mean", "norm_std", "stream"}  (--init <out>/init.pt)

Quantization is symmetric per row with scale = max|row| / 127, so dequantized rows still have max|q| = 127 and
re-exporting must reproduce the original file byte for byte; --verify checks exactly that.

  .venv/Scripts/python f1/dequant_tnm.py ../third_party/oido/models/oido_es.tnm \
      ../third_party/oido/models/oido_es/tokenizer.model models/f1/oido_es_fp --verify
"""

import argparse
import os
import shutil
import struct
import sys
from pathlib import Path

import numpy as np
import torch

# OIDO_DIR overrides the location of the Oído checkout (Kaggle/Colab clone it next to the notebook).
OIDO_TRAIN = Path(os.environ.get("OIDO_DIR", Path(__file__).resolve().parents[2] / "third_party" / "oido")) / "train"
sys.path.insert(0, str(OIDO_TRAIN))


class Reader:
    """Mirror of export.W: every f32/qlin block starts 16-byte aligned."""

    def __init__(self, buf: bytes):
        self.buf, self.pos = buf, 0

    def align(self, a=16):
        self.pos += (-self.pos) % a

    def f32(self, n: int) -> torch.Tensor:
        self.align()
        out = np.frombuffer(self.buf, dtype="<f4", count=n, offset=self.pos).copy()
        self.pos += 4 * n
        return torch.from_numpy(out)

    def qlin(self, n: int, k: int, bits: int):
        """Returns (dequantized weight (n, k), bias (n,))."""
        assert bits == 8, "only int8 models are supported (oido_es.tnm is int8)"
        kp = (k + 15) // 16 * 16
        self.align()
        q = np.frombuffer(self.buf, dtype=np.int8, count=n * kp, offset=self.pos).reshape(n, kp)[:, :k]
        self.pos += n * kp
        s = self.f32(n)
        b = self.f32(n)
        return torch.from_numpy(q.astype(np.float32)) * s[:, None], b


def read_tnm(path: Path):
    buf = Path(path).read_bytes()
    assert buf[:4] == b"TNM1", buf[:4]
    hdr = struct.unpack_from("<15I", buf, 4)
    _, d, h, ff, k, layers, conv_ch, vocab, bits, rnnt, flags, chunk, left, _, _ = hdr
    assert not rnnt, "transducer models are not supported"
    r = Reader(buf)
    r.pos = 4 + 15 * 4
    sd = {}
    sd["preprocessor.featurizer.window"] = r.f32(400)
    sd["preprocessor.featurizer.fb"] = r.f32(257 * 80).reshape(257, 80).t().contiguous()[None]  # (1, 80, 257)
    C = conv_ch * 11  # 176 channels: header stores 16 for the C engine's tile, recover from d below
    C = d
    sd["encoder.pre_encode.conv.0.weight"] = r.f32(C * 9).reshape(C, 1, 3, 3)
    sd["encoder.pre_encode.conv.0.bias"] = r.f32(C)
    w, b = r.qlin(C, C * 9, 8)
    sd["encoder.pre_encode.conv.2.weight"], sd["encoder.pre_encode.conv.2.bias"] = w.reshape(C, C, 3, 3), b
    sub_in = C * 20  # 80 mel bins -> 40 -> 20 after two stride-2 convs
    sd["encoder.pre_encode.out.weight"], sd["encoder.pre_encode.out.bias"] = r.qlin(d, sub_in, 8)
    dk = d // h
    for i in range(layers):
        p = f"encoder.layers.{i}."

        def ln(name):
            sd[p + name + ".weight"] = r.f32(d)
            sd[p + name + ".bias"] = r.f32(d)

        ln("norm_feed_forward1")
        sd[p + "feed_forward1.linear1.weight"], sd[p + "feed_forward1.linear1.bias"] = r.qlin(ff, d, bits)
        sd[p + "feed_forward1.linear2.weight"], sd[p + "feed_forward1.linear2.bias"] = r.qlin(d, ff, bits)
        ln("norm_self_att")
        w, b = r.qlin(3 * d, d, bits)
        for j, name in enumerate(("linear_q", "linear_k", "linear_v")):
            sd[p + f"self_attn.{name}.weight"] = w[j * d:(j + 1) * d].clone()
            sd[p + f"self_attn.{name}.bias"] = b[j * d:(j + 1) * d].clone()
        sd[p + "self_attn.linear_out.weight"], sd[p + "self_attn.linear_out.bias"] = r.qlin(d, d, bits)
        sd[p + "self_attn.linear_pos.weight"], _ = r.qlin(d, d, 8)
        sd[p + "self_attn.pos_bias_u"] = r.f32(d).reshape(h, dk)
        sd[p + "self_attn.pos_bias_v"] = r.f32(d).reshape(h, dk)
        ln("norm_conv")
        w, b = r.qlin(2 * d, d, bits)
        sd[p + "conv.pointwise_conv1.weight"], sd[p + "conv.pointwise_conv1.bias"] = w[:, :, None], b
        sd[p + "conv.depthwise_conv.weight"] = r.f32(d * k).reshape(d, 1, k)  # BatchNorm already folded in
        sd[p + "conv.depthwise_conv.bias"] = r.f32(d)
        # Identity BatchNorm: NemoSmall.load_nemo re-folds it as s = 1/sqrt(var + 1e-5) = 1, shift 0.
        sd[p + "conv.batch_norm.weight"] = torch.ones(d)
        sd[p + "conv.batch_norm.bias"] = torch.zeros(d)
        sd[p + "conv.batch_norm.running_mean"] = torch.zeros(d)
        sd[p + "conv.batch_norm.running_var"] = torch.full((d,), 1.0 - 1e-5)
        w, b = r.qlin(d, d, bits)
        sd[p + "conv.pointwise_conv2.weight"], sd[p + "conv.pointwise_conv2.bias"] = w[:, :, None], b
        ln("norm_feed_forward2")
        sd[p + "feed_forward2.linear1.weight"], sd[p + "feed_forward2.linear1.bias"] = r.qlin(ff, d, bits)
        sd[p + "feed_forward2.linear2.weight"], sd[p + "feed_forward2.linear2.bias"] = r.qlin(d, ff, bits)
        ln("norm_out")
    w, b = r.qlin(vocab + 1, d, 8)
    sd["decoder.decoder_layers.0.weight"], sd["decoder.decoder_layers.0.bias"] = w[:, :, None], b
    r.align()
    for _ in range(vocab):  # token pieces: length byte + bytes
        n = r.buf[r.pos]
        r.pos += 1 + n
    norm_mean = norm_std = None
    if flags & 1:
        norm_mean, norm_std = r.f32(80), r.f32(80)
    meta = dict(d=d, heads=h, ff=ff, kernel=k, layers=layers, vocab=vocab, bits=bits, flags=flags,
                chunk=chunk, left=left)
    return sd, norm_mean, norm_std, meta


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tnm")
    ap.add_argument("tokenizer")
    ap.add_argument("out")
    ap.add_argument("--verify", action="store_true", help="re-export and compare byte for byte")
    a = ap.parse_args()

    from nemo_small import NemoSmall

    sd, mean, std, meta = read_tnm(Path(a.tnm))
    print("header:", meta)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    torch.save(sd, out / "state_dict_plain.pt")
    shutil.copy(a.tokenizer, out / "tokenizer.model")
    model = NemoSmall(sd)
    init = {"model": model.state_dict(), "norm_mean": mean, "norm_std": std, "stream": bool(meta["flags"] & 2),
            "step": 0, "source": Path(a.tnm).name}
    torch.save(init, out / "init.pt")
    print(f"wrote {out}/state_dict_plain.pt, init.pt ({sum(v.numel() for v in model.state_dict().values())/1e6:.2f} M values)")

    if a.verify:
        from export_nemo import export

        re_path = out / "reexport.tnm"
        export(str(out), str(re_path), meta["bits"], str(out / "init.pt"), str(out / "tokenizer.model"),
               chunk=meta["chunk"] or 32, left=meta["left"] or 128)
        orig, new = Path(a.tnm).read_bytes(), re_path.read_bytes()
        if orig == new:
            print(f"VERIFY OK: re-export is byte-identical ({len(new)} bytes)")
        else:
            diff = next((i for i, (x, y) in enumerate(zip(orig, new)) if x != y), min(len(orig), len(new)))
            n_diff = sum(x != y for x, y in zip(orig, new))
            print(f"VERIFY MISMATCH: sizes {len(orig)} vs {len(new)}, first difference at byte {diff}, "
                  f"{n_diff} differing bytes")
            sys.exit(1)


if __name__ == "__main__":
    main()
