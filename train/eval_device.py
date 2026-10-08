"""Runs the packed word classifiers on the ESP32-S3 and compares them with the PC reference.

  .venv/Scripts/python train/eval_device.py --n 300

Every model sees the same first-N test windows (centred, clean), built exactly as in training.
Results: results/device_kws.json (summary per model) and results/raw/device_kws.jsonl (per window).
"""

import argparse
import json
import sys
import time

import numpy as np

from data import REPO, corpus, load_segments, vocabulary
from train_kws import UNK, class_index, place

sys.path.insert(0, str(REPO / "host"))
from s3bench.device import Device, DeviceError  # noqa: E402


def run_with_retry(dev, pcm, feature, k, model_idx, attempts=3) -> dict:
    """The native USB link occasionally drops a 64-byte packet; resend the window when it does."""
    for attempt in range(attempts):
        try:
            return dev.run(pcm, feature, "kws", utt_id=k, model=model_idx).metrics
        except (ValueError, KeyError, TimeoutError, DeviceError) as err:
            print(f"  window {k} attempt {attempt + 1} failed: {err!r}", flush=True)
            time.sleep(0.2)
            dev.ser.reset_input_buffer()
    raise DeviceError(f"window {k} failed {attempts} times")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--port", default="auto")
    p.add_argument("--n", type=int, default=300)
    p.add_argument("--only", nargs="*", help="model names from models/packed_index.json")
    args = p.parse_args()

    models_dir = REPO / "models" if corpus() == "v1" else REPO / "models" / corpus()
    index = {int(k): v for k, v in json.loads((models_dir / "packed_index.json").read_text()).items()}
    seg = load_segments()
    vocab = vocabulary()
    test_ids = np.array([i for i in range(len(seg)) if seg.splits[i] == "test"])[:args.n]
    windows = place(seg, test_ids, None).numpy().astype(np.int16)

    (REPO / "results" / "raw").mkdir(parents=True, exist_ok=True)
    out = REPO / "results" / ("device_kws.json" if corpus() == "v1" else f"device_kws_{corpus()}.json")
    # --only re-runs a subset and merges it into the existing summary.
    summary = json.loads(out.read_text(encoding="utf-8")) if args.only and out.exists() else {}
    with Device(args.port) as dev, open(REPO / "results" / "raw" / out.with_suffix(".jsonl").name, "a" if args.only else "w", encoding="utf-8") as raw:
        for model_idx, name in index.items():
            if args.only and name not in args.only:
                continue
            model_dir, precision = name.split("@")
            metrics = json.loads((models_dir / model_dir / "metrics.json").read_text(encoding="utf-8"))
            classes, labels = class_index(seg.words, metrics["tier"], vocab)
            unk = classes.index(UNK) if UNK in classes else -1
            gold = labels[test_ids]
            preds, t_feat, t_asr, load_us, model_bytes, heap_min = [], [], [], 0, 0, []
            t0 = time.time()
            try:
                results = [run_with_retry(dev, pcm, metrics["feature"], k, model_idx) for k, pcm in enumerate(windows)]
            except DeviceError as err:
                print(f"{name} SKIPPED: {err}", flush=True)
                summary[name] = {"feature": metrics["feature"], "tier": metrics["tier"], "error": str(err)}
                out.write_text(json.dumps(summary, indent=2), encoding="utf-8")
                continue
            for k, m in enumerate(results):
                preds.append(m["class"]); t_feat.append(m["t_feat_us"]); t_asr.append(m["t_asr_us"])
                load_us = max(load_us, m["load_us"]); model_bytes = max(model_bytes, m["model_bytes"])
                heap_min.append(m["heap_int_min"])
                raw.write(json.dumps({"model": name, "k": k, "gold": int(gold[k]), **m}) + "\n")
            pred = np.array(preds)
            inv = gold != unk
            summary[name] = {
                "feature": metrics["feature"], "tier": metrics["tier"], "n": len(pred),
                "device_acc": float((pred == gold).mean()),
                "device_acc_in_vocab": float((pred[inv] == gold[inv]).mean()) if inv.any() else None,
                "precision": precision, "pc_float_acc": metrics["test"]["acc"],
                "pc_quant_acc": metrics.get(f"test_{precision}", {}).get("acc"),
                "t_feat_ms": float(np.median(t_feat) / 1000), "t_asr_ms": float(np.median(t_asr) / 1000),
                "load_ms": load_us / 1000, "model_bytes": model_bytes, "espdl_bytes": metrics.get(f"espdl_bytes_{precision}"),
                "heap_int_min": int(min(heap_min)), "wall_s": round(time.time() - t0, 1),
            }
            print(name, json.dumps(summary[name]), flush=True)
            out.write_text(json.dumps(summary, indent=2), encoding="utf-8")  # keep partial results
    out.write_text(json.dumps(summary, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
