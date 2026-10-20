"""Phase F2: smaller variants of the Conformer-CTC for the Oído engine, and an exporter for any size.

oido/train/export_nemo.py writes a fixed header (d=176, 4 heads, FF 704, kernel 31, 16 layers). The engine
(tasr_nemo.c) reads every dimension from that header, so this exporter writes the real dimensions of the
model it is given and otherwise follows export_nemo.py byte for byte.

Layer dropping (keeping an evenly spaced subset of the 16 layers) is the usual initialisation for
distilling a shallower student; here it is also used, untrained, to measure on the board how the
real-time factor scales with depth.

  .venv/Scripts/python f2/shrink_export.py --layers 8 --out models/f2/oido_es_L8.tnm
"""

import argparse
import os
import struct
import sys
from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
OIDO = Path(os.environ.get("OIDO_DIR", ROOT.parent / "third_party" / "oido"))
sys.path.insert(0, str(OIDO / "train"))
from export import W  # noqa: E402
from nemo_small import NemoSmall  # noqa: E402

FP_DIR = ROOT / "models" / "f1" / "oido_es_fp"


def load_full(fp_dir: Path = FP_DIR):
    sd = torch.load(fp_dir / "state_dict_plain.pt", map_location="cpu")
    init = torch.load(fp_dir / "init.pt", map_location="cpu")
    m = NemoSmall(sd).eval()
    m.load_state_dict(init["model"])
    return m, init


def drop_layers(m: NemoSmall, keep: int) -> NemoSmall:
    n = len(m.layers)
    idx = sorted({round(i * (n - 1) / max(1, keep - 1)) for i in range(keep)}) if keep > 1 else [n - 1]
    m.layers = torch.nn.ModuleList([m.layers[i] for i in idx])
    return m


def export_any(m: NemoSmall, out: Path, tokenizer: Path, norm_mean, norm_std, stream: bool,
               bits: int = 8, chunk: int = 32, left: int = 128) -> None:
    import sentencepiece as spm

    L0 = m.layers[0]
    d, h, ff, k = m.d, L0.h, L0.ff1_l1.out_features, L0.dw.kernel_size[0]
    sc = m.conv0.out_channels
    sp = spm.SentencePieceProcessor(model_file=str(tokenizer))
    V = sp.get_piece_size()
    fixed = norm_mean is not None
    flags = (1 if fixed else 0) | (2 if stream else 0)
    w = W()
    w.buf += b"TNM1" + struct.pack("<15I", 1, d, h, ff, k, len(m.layers), sc, V, bits, 0, flags,
                                   chunk if stream else 0, left if stream else 0, 0, 0)
    w.f32(m.pre.window)
    w.f32(m.pre.fb.t().contiguous().reshape(-1))
    w.f32(m.conv0.weight.reshape(-1)); w.f32(m.conv0.bias)
    w.qlin(m.conv2.weight.flatten(1), m.conv2.bias, 8)
    w.qlin(m.sub_out.weight, m.sub_out.bias, 8)
    for L in m.layers:
        def ln(n):
            w.f32(n.weight); w.f32(n.bias)
        ln(L.norm_feed_forward1)
        w.qlin(L.ff1_l1.weight, L.ff1_l1.bias, bits); w.qlin(L.ff1_l2.weight, L.ff1_l2.bias, bits)
        ln(L.norm_self_att)
        w.qlin(torch.cat([L.linear_q.weight, L.linear_k.weight, L.linear_v.weight]),
               torch.cat([L.linear_q.bias, L.linear_k.bias, L.linear_v.bias]), bits)
        w.qlin(L.linear_out.weight, L.linear_out.bias, bits)
        w.qlin(L.linear_pos.weight, None, 8)
        w.f32(L.pos_bias_u.reshape(-1)); w.f32(L.pos_bias_v.reshape(-1))
        ln(L.norm_conv)
        w.qlin(L.pw1.weight, L.pw1.bias, bits)
        w.f32(L.dw.weight.reshape(-1)); w.f32(L.dw.bias)
        w.qlin(L.pw2.weight, L.pw2.bias, bits)
        ln(L.norm_feed_forward2)
        w.qlin(L.ff2_l1.weight, L.ff2_l1.bias, bits); w.qlin(L.ff2_l2.weight, L.ff2_l2.bias, bits)
        ln(L.norm_out)
    w.qlin(m.head.weight, m.head.bias, 8)
    w.align()
    for i in range(V):
        b = sp.id_to_piece(i).replace("▁", " ").encode()
        if sp.is_unknown(i) or sp.is_control(i):
            b = b""
        w.buf += bytes([len(b)]) + b
    if fixed:
        w.f32(norm_mean.float()); w.f32(norm_std.float())
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(w.buf)
    n_params = sum(p.numel() for p in m.parameters())
    print(f"wrote {out}: {len(w.buf) / 1e6:.2f} MB, {len(m.layers)} layers, {n_params / 1e6:.2f} M parameters")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--layers", type=int, default=16)
    ap.add_argument("--out", required=True)
    ap.add_argument("--fp_dir", default=str(FP_DIR), help="dequantized Oído model (f1/dequant_tnm.py)")
    ap.add_argument("--student", default="", help="trained student (f2/train_student.py last.pt): export it")
    a = ap.parse_args()
    fp = Path(a.fp_dir)
    m, init = load_full(fp)
    if a.student:
        ck = torch.load(a.student, map_location="cpu")
        m = drop_layers(m, ck["layers"])
        m.load_state_dict(ck["model"])
        init = ck
    elif a.layers < len(m.layers):
        m = drop_layers(m, a.layers)
    export_any(m, Path(a.out), fp / "tokenizer.model", init["norm_mean"], init["norm_std"], init["stream"])


if __name__ == "__main__":
    main()
