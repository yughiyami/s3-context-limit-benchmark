"""Trains one DS-CNN word classifier for a (front-end, vocabulary tier) pair.

  .venv/Scripts/python train/train_kws.py --feature mfcc13 --tier 300

Classes: the `tier` most frequent words, plus <unk> for every other word when the tier
does not cover the whole vocabulary. Outputs go to models/kws_<feature>_t<tier>/.
"""

import argparse
import json
import math
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

from data import REPO, load_segments, vocabulary
from features import DIMS, WINDOW_SAMPLES, compute
from models import DSCNN

UNK = "<unk>"


def class_index(words: list[str], tier: int, vocab: list[str]) -> tuple[list[str], np.ndarray]:
    classes = vocab[:tier] + ([UNK] if tier < len(vocab) else [])
    idx = {w: i for i, w in enumerate(classes)}
    unk = idx.get(UNK, -1)
    return classes, np.array([idx.get(w, unk) for w in words])


def place(segments, ids, rng: np.random.Generator | None) -> torch.Tensor:
    """1 s windows; segment centred (eval) or at a random offset (train); longer ones cropped."""
    out = np.zeros((len(ids), WINDOW_SAMPLES), dtype=np.float32)
    for row, i in enumerate(ids):
        x = segments.get(i).astype(np.float32)
        if len(x) > WINDOW_SAMPLES:
            start = rng.integers(0, len(x) - WINDOW_SAMPLES + 1) if rng else (len(x) - WINDOW_SAMPLES) // 2
            x = x[start:start + WINDOW_SAMPLES]
        slack = WINDOW_SAMPLES - len(x)
        off = rng.integers(0, slack + 1) if rng else slack // 2
        out[row, off:off + len(x)] = x
    return torch.from_numpy(out)


def augment(pcm: torch.Tensor, rng: np.random.Generator) -> torch.Tensor:
    b = pcm.shape[0]
    # Speed perturbation: linear resampling around the window centre, one factor per sample.
    speed = torch.from_numpy(rng.uniform(0.9, 1.1, (b, 1))).float()
    grid = torch.arange(WINDOW_SAMPLES, dtype=torch.float32)[None, :]
    pos = (grid - WINDOW_SAMPLES / 2) * speed + WINDOW_SAMPLES / 2
    lo = pos.floor().clamp(0, WINDOW_SAMPLES - 2).long()
    frac = (pos - lo).clamp(0, 1)
    valid = (pos >= 0) & (pos <= WINDOW_SAMPLES - 1)
    interp = pcm.gather(1, lo) * (1 - frac) + pcm.gather(1, lo + 1) * frac
    out = torch.where(valid, interp, torch.zeros(()))
    gain = torch.from_numpy(10 ** (rng.uniform(-6, 6, (b, 1)) / 20)).float()
    out = out * gain
    power = out.pow(2).mean(1, keepdim=True).clamp_min(1.0)
    snr_db = torch.from_numpy(rng.uniform(10, 40, (b, 1))).float()
    noise = torch.randn_like(out) * torch.sqrt(power / 10 ** (snr_db / 10))
    return (out + noise).clamp(-32768, 32767)


def evaluate(model, feature, segments, ids, labels, unk_idx, batch=512) -> dict:
    model.eval()
    preds = []
    with torch.no_grad():
        for s in range(0, len(ids), batch):
            feats = compute(feature, place(segments, ids[s:s + batch], None)).unsqueeze(1)
            feats = feats.to(memory_format=torch.channels_last)
            preds.append(model(feats).argmax(1).numpy())
    pred = np.concatenate(preds)
    gold = labels[ids]
    in_vocab = gold != unk_idx
    res = {"n": int(len(ids)), "acc": float((pred == gold).mean()),
           "acc_in_vocab": float((pred[in_vocab] == gold[in_vocab]).mean()) if in_vocab.any() else None}
    if unk_idx >= 0 and (~in_vocab).any():
        res["unk_recall"] = float((pred[~in_vocab] == unk_idx).mean())
        res["unk_false_accept"] = float((pred[~in_vocab] != unk_idx).mean())
        res["in_vocab_rejected"] = float((pred[in_vocab] == unk_idx).mean())
    return res


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--feature", choices=list(DIMS), required=True)
    p.add_argument("--tier", type=int, required=True)
    p.add_argument("--epochs", type=int, default=20)
    p.add_argument("--steps", type=int, default=200)
    p.add_argument("--batch", type=int, default=128)
    p.add_argument("--unk-share", type=float, default=0.15)
    p.add_argument("--seed", type=int, default=0)
    p.add_argument("--threads", type=int, default=4, help="4 beats 8 on this CPU; run jobs in parallel instead")
    args = p.parse_args()

    torch.set_num_threads(args.threads)
    torch.manual_seed(args.seed)
    rng = np.random.default_rng(args.seed)
    seg = load_segments()
    vocab = vocabulary()
    tier = min(args.tier, len(vocab))
    classes, labels = class_index(seg.words, tier, vocab)
    unk_idx = classes.index(UNK) if UNK in classes else -1

    train_ids = np.array([i for i in range(len(seg)) if seg.splits[i] == "train"])
    test_ids = np.array([i for i in range(len(seg)) if seg.splits[i] == "test"])

    # Class-balanced sampling; <unk> gets a fixed share of each batch.
    counts = np.bincount(labels[train_ids], minlength=len(classes)).astype(np.float64)
    w = 1.0 / counts[labels[train_ids]]
    if unk_idx >= 0:
        is_unk = labels[train_ids] == unk_idx
        w[is_unk] *= args.unk_share / max(1e-9, w[is_unk].sum())
        w[~is_unk] *= (1 - args.unk_share) / w[~is_unk].sum()
    w /= w.sum()

    # Normalization stats from clean, centred train windows.
    stat_ids = rng.choice(train_ids, size=min(4000, len(train_ids)), replace=False)
    stat_feats = compute(args.feature, place(seg, stat_ids, None))
    mean, std = stat_feats.mean((0, 1)), stat_feats.std((0, 1)).clamp_min(1e-3)

    model = DSCNN(len(classes), mean, std).to(memory_format=torch.channels_last)  # ~2x faster depthwise on CPU
    opt = torch.optim.AdamW(model.parameters(), lr=3e-3, weight_decay=1e-4)
    total = args.epochs * args.steps
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: 0.5 * (1 + math.cos(math.pi * s / total)))

    out_dir = REPO / "models" / f"kws_{args.feature}_t{tier}"
    out_dir.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    for epoch in range(args.epochs):
        model.train()
        running = 0.0
        for _ in range(args.steps):
            ids = rng.choice(train_ids, size=args.batch, p=w)
            feats = compute(args.feature, augment(place(seg, ids, rng), rng)).unsqueeze(1)
            feats = feats.to(memory_format=torch.channels_last)
            loss = F.cross_entropy(model(feats), torch.from_numpy(labels[ids]), label_smoothing=0.05)
            opt.zero_grad(); loss.backward(); opt.step(); sched.step()
            running += loss.item()
        if epoch % 5 == 4 or epoch == args.epochs - 1:
            ev = evaluate(model, args.feature, seg, test_ids, labels, unk_idx)
            print(f"epoch {epoch + 1:3d} loss={running / args.steps:.3f} test={ev} {time.time() - t0:.0f}s", flush=True)

    metrics = {"feature": args.feature, "tier": tier, "classes": len(classes),
               "params": sum(p.numel() for p in model.parameters()),
               "train_seconds": round(time.time() - t0, 1),
               "test": evaluate(model, args.feature, seg, test_ids, labels, unk_idx)}
    model = model.to(memory_format=torch.contiguous_format)
    torch.save({"state": model.state_dict(), "classes": classes, "feature": args.feature,
                "mean": mean, "std": std}, out_dir / "model.pt")
    (out_dir / "classes.txt").write_text("\n".join(classes) + "\n", encoding="utf-8")
    (out_dir / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    # Calibration windows for int8 quantization (clean, centred, from train split).
    calib_ids = rng.choice(train_ids, size=512, replace=False)
    np.save(out_dir / "calib.npy", compute(args.feature, place(seg, calib_ids, None)).unsqueeze(1).numpy())
    print(json.dumps(metrics))


if __name__ == "__main__":
    main()
