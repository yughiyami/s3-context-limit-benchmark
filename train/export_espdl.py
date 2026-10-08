"""Quantizes trained DS-CNN models to int8 .espdl for ESP32-S3 and packs them for the "model" partition.

  .venv/Scripts/python train/export_espdl.py                # every models/kws_* with a model.pt
  .venv/Scripts/python train/export_espdl.py --pack-only

Writes models/<name>/model.espdl, adds int8 test accuracy (esp-ppq simulation) to metrics.json,
and packs all models into models/packed.espdl plus models/packed_index.json (model index -> name).
"""

import argparse
import json
import shutil
import subprocess
import sys

import numpy as np
import torch
from torch.utils.data import DataLoader

from data import REPO, corpus, load_segments
from features import DIMS, N_FRAMES, compute
from models import build
from train_kws import UNK, class_index, place
from data import vocabulary

# v1 keeps its original layout (models/kws_*); later corpora live in models/<corpus>/<arch>_*.
MODELS = REPO / "models" if corpus() == "v1" else REPO / "models" / corpus()
MODEL_GLOB = "kws_*" if corpus() == "v1" else "*_t*"
PACKER = REPO / "firmware" / "managed_components" / "espressif__esp-dl" / "fbs_loader" / "pack_espdl_models.py"


def load(model_dir):
    ckpt = torch.load(model_dir / "model.pt", weights_only=False)
    model = build(ckpt.get("arch", "dscnn"), len(ckpt["classes"]), ckpt["mean"], ckpt["std"], ckpt["mean"].numel())
    model.load_state_dict(ckpt["state"])
    return model.eval(), ckpt


def quantized_accuracy(graph, feature, tier, n_eval: int) -> dict:
    from esp_ppq.executor import TorchExecutor

    seg = load_segments()
    classes, labels = class_index(seg.words, tier, vocabulary())
    unk = classes.index(UNK) if UNK in classes else -1
    test_ids = np.array([i for i in range(len(seg)) if seg.splits[i] == "test"])[:n_eval]
    executor = TorchExecutor(graph=graph, device="cpu")
    preds = []
    for s in range(0, len(test_ids), 64):
        feats = compute(feature, place(seg, test_ids[s:s + 64], None)).unsqueeze(1)
        for row in feats:  # exported graph has batch size 1
            preds.append(int(executor.forward(inputs=row.unsqueeze(0))[0].argmax()))
    pred, gold = np.array(preds), labels[test_ids]
    inv = gold != unk
    return {"n": int(len(test_ids)), "acc": float((pred == gold).mean()),
            "acc_in_vocab": float((pred[inv] == gold[inv]).mean()) if inv.any() else None}


# int8 uses esp-ppq layer-wise equalization: at 1121 words the last pointwise conv amplified
# upstream int8 noise to 56% noise/signal and accuracy fell to 19.5% (mfcc13); equalization brings
# it back to 87.3%. Forcing only the last conv + head to int16 did not help (19.1%), because the
# error originates upstream. int16 runs the whole network in 16 bits.
PRECISIONS = ("int8", "int16")


def export(model_dir, n_eval: int, precision: str = "int8") -> None:
    from esp_ppq.api import espdl_quantize_torch

    model, ckpt = load(model_dir)
    feature = ckpt["feature"]
    calib = torch.from_numpy(np.load(model_dir / "calib.npy"))
    loader = DataLoader(calib, batch_size=1, shuffle=False)
    from esp_ppq.api.setting import QuantizationSettingFactory

    # int16 keeps esp-ppq's built-in default (setting=None): passing espdl_setting() explicitly
    # gave worse int16 accuracy (logmel40 at 1121 words: 38.7% vs 76.7% with the default).
    setting = None
    if precision == "int8":
        setting = QuantizationSettingFactory.espdl_setting()
        setting.equalization = True
        setting.equalization_setting.iterations = 10
        setting.equalization_setting.value_threshold = 0.4
    out_file = model_dir / f"model_{precision}.espdl"
    graph = espdl_quantize_torch(
        model=model, espdl_export_file=str(out_file), calib_dataloader=loader,
        calib_steps=len(calib), input_shape=[1, 1, N_FRAMES, DIMS[feature]], target="esp32s3",
        num_of_bits=16 if precision == "int16" else 8, setting=setting,
        device="cpu", error_report=False, export_test_values=False, verbose=0)
    metrics = json.loads((model_dir / "metrics.json").read_text(encoding="utf-8"))
    metrics[f"test_{precision}"] = quantized_accuracy(graph, feature, metrics["tier"], n_eval)
    metrics[f"espdl_bytes_{precision}"] = out_file.stat().st_size
    (model_dir / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(f"{model_dir.name}: float acc={metrics['test']['acc']:.3f} {precision} acc={metrics[f'test_{precision}']['acc']:.3f} "
          f"size={out_file.stat().st_size} B", flush=True)


def packed_names(path) -> list[str]:
    """Model names in the order they are stored in a PDL3 package (the on-device index order)."""
    import struct

    buf = path.read_bytes()
    assert buf[:4] == b"PDL3", buf[:4]
    (count,) = struct.unpack_from("<I", buf, 56)
    names = []
    for i in range(count):
        _, name_off, name_len = struct.unpack_from("<III", buf, 60 + 12 * i)
        names.append(buf[name_off:name_off + name_len].decode())
    return names


def pack() -> None:
    # The esp-dl packer sorts input paths as strings ("t500\..." sorts before "t50\..." on
    # Windows), so the index is read back from the package header instead of being assumed.
    stage = MODELS / "_pack"
    shutil.rmtree(stage, ignore_errors=True)
    stage.mkdir()
    for f in MODELS.glob(f"{MODEL_GLOB}/model_int*.espdl"):
        shutil.copy(f, stage / f"{f.parent.name}@{f.stem.split('_', 1)[1]}.espdl")
    out = MODELS / "packed.espdl"
    subprocess.run([sys.executable, str(PACKER), "-m", str(stage), "-o", str(out)], check=True,
                   stdout=subprocess.DEVNULL)
    index = {i: name.removesuffix(".espdl") for i, name in enumerate(packed_names(out))}
    (MODELS / "packed_index.json").write_text(json.dumps(index, indent=2), encoding="utf-8")
    print(f"packed {len(index)} models -> {out} ({out.stat().st_size} B)")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--only", nargs="*", help="model directory names (default: all)")
    p.add_argument("--n-eval", type=int, default=1500, help="test windows for the int8 accuracy check")
    p.add_argument("--pack-only", action="store_true")
    p.add_argument("--precision", choices=PRECISIONS, nargs="+", default=list(PRECISIONS))
    args = p.parse_args()
    if not args.pack_only:
        dirs = [MODELS / n for n in args.only] if args.only else sorted(d.parent for d in MODELS.glob(f"{MODEL_GLOB}/model.pt"))
        for d in dirs:
            for precision in args.precision:
                export(d, args.n_eval, precision)
    pack()


if __name__ == "__main__":
    main()
