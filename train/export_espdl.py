"""Quantizes trained DS-CNN models to int8 .espdl for ESP32-S3 and packs them for the "model" partition.

  .venv/Scripts/python train/export_espdl.py                # every models/kws_* with a model.pt
  .venv/Scripts/python train/export_espdl.py --pack-only

Writes models/<name>/model.espdl, adds int8 test accuracy (esp-ppq simulation) to metrics.json,
and packs all models into models/packed.espdl plus models/packed_index.json (model index -> name).
"""

import argparse
import json
import subprocess
import sys

import numpy as np
import torch
from torch.utils.data import DataLoader

from data import REPO, load_segments
from features import DIMS, N_FRAMES, compute
from models import DSCNN
from train_kws import UNK, class_index, place
from data import vocabulary

MODELS = REPO / "models"
PACKER = REPO / "firmware" / "managed_components" / "espressif__esp-dl" / "fbs_loader" / "pack_espdl_models.py"


def load(model_dir):
    ckpt = torch.load(model_dir / "model.pt", weights_only=False)
    model = DSCNN(len(ckpt["classes"]), ckpt["mean"], ckpt["std"])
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


def export(model_dir, n_eval: int) -> None:
    from esp_ppq.api import espdl_quantize_torch

    model, ckpt = load(model_dir)
    feature = ckpt["feature"]
    calib = torch.from_numpy(np.load(model_dir / "calib.npy"))
    loader = DataLoader(calib, batch_size=1, shuffle=False)
    graph = espdl_quantize_torch(
        model=model, espdl_export_file=str(model_dir / "model.espdl"), calib_dataloader=loader,
        calib_steps=len(calib), input_shape=[1, 1, N_FRAMES, DIMS[feature]], target="esp32s3",
        num_of_bits=8, device="cpu", error_report=False, export_test_values=False, verbose=0)
    metrics = json.loads((model_dir / "metrics.json").read_text(encoding="utf-8"))
    metrics["test_int8"] = quantized_accuracy(graph, feature, metrics["tier"], n_eval)
    metrics["espdl_bytes"] = (model_dir / "model.espdl").stat().st_size
    (model_dir / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(f"{model_dir.name}: float acc={metrics['test']['acc']:.3f} int8 acc={metrics['test_int8']['acc']:.3f} "
          f"size={metrics['espdl_bytes']} B", flush=True)


def pack() -> None:
    files = sorted(MODELS.glob("kws_*/model.espdl"))
    index = {i: f.parent.name for i, f in enumerate(files)}
    subprocess.run([sys.executable, str(PACKER), "-m", *map(str, files), "-o", str(MODELS / "packed.espdl")], check=True)
    (MODELS / "packed_index.json").write_text(json.dumps(index, indent=2), encoding="utf-8")
    print(f"packed {len(files)} models -> {MODELS / 'packed.espdl'} ({(MODELS / 'packed.espdl').stat().st_size} B)")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--only", nargs="*", help="model directory names (default: all)")
    p.add_argument("--n-eval", type=int, default=1500, help="test windows for the int8 accuracy check")
    p.add_argument("--pack-only", action="store_true")
    args = p.parse_args()
    if not args.pack_only:
        dirs = [MODELS / n for n in args.only] if args.only else sorted(d.parent for d in MODELS.glob("kws_*/model.pt"))
        for d in dirs:
            export(d, args.n_eval)
    pack()


if __name__ == "__main__":
    main()
