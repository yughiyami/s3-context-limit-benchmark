"""Trains one DS-CNN word classifier for a (front-end, vocabulary tier) pair.

  .venv/Scripts/python train/train_kws.py --feature mfcc13 --tier 300

Classes: the `tier` most frequent words, plus <unk> for every other word when the tier
does not cover the whole vocabulary. Outputs go to models/kws_<feature>_t<tier>/.
"""

import argparse
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F

from data import REPO, load_segments, vocabulary
from features import DIMS, WINDOW_SAMPLES, compute
from data import corpus
from models import build

UNK = "<unk>"
CLEAN_SHARE = 0.3  # fraction of training windows left without additive noise


def disable_power_throttling() -> None:
    """Windows 11 runs background processes in EcoQoS (~1 core); opt this process out."""
    if sys.platform != "win32":
        return
    import ctypes

    class State(ctypes.Structure):
        _fields_ = [("Version", ctypes.c_ulong), ("ControlMask", ctypes.c_ulong), ("StateMask", ctypes.c_ulong)]

    execution_speed = 0x1
    state = State(1, execution_speed, 0)  # control the flag, and turn it off
    kernel32 = ctypes.windll.kernel32
    kernel32.SetProcessInformation(kernel32.GetCurrentProcess(), 4,  # ProcessPowerThrottling
                                   ctypes.byref(state), ctypes.sizeof(state))
    # Block idle sleep while this process runs (ES_CONTINUOUS | ES_SYSTEM_REQUIRED); a laptop
    # that suspends mid-run stalls training for hours. Lid close and critical battery still win.
    kernel32.SetThreadExecutionState(0x80000000 | 0x00000001)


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
    n = pcm.shape[1]
    grid = torch.arange(n, dtype=torch.float32)[None, :]
    pos = (grid - n / 2) * speed + n / 2
    lo = pos.floor().clamp(0, n - 2).long()
    frac = (pos - lo).clamp(0, 1)
    valid = (pos >= 0) & (pos <= n - 1)
    interp = pcm.gather(1, lo) * (1 - frac) + pcm.gather(1, lo + 1) * frac
    out = torch.where(valid, interp, torch.zeros(()))
    gain = torch.from_numpy(10 ** (rng.uniform(-6, 6, (b, 1)) / 20)).float()
    out = out * gain
    power = out.pow(2).mean(1, keepdim=True).clamp_min(1.0)
    snr_db = torch.from_numpy(rng.uniform(10, 40, (b, 1))).float()
    noise = torch.randn_like(out) * torch.sqrt(power / 10 ** (snr_db / 10))
    # Keep a share of examples noise-free: evaluation windows are zero-padded, and log-mel maps
    # digital silence to a constant floor the model must also see during training. Without
    # this, log-mel test accuracy at 300 words was 60% clean vs 84% with light noise.
    clean = torch.from_numpy(rng.random((b, 1)) < CLEAN_SHARE)
    noise = torch.where(clean, torch.zeros(()), noise)
    return (out + noise).clamp(-32768, 32767)


class BatchStream(torch.utils.data.IterableDataset):
    """Endless augmented feature batches, built in DataLoader worker processes.

    Batch preparation (placement, augmentation, front-end) costs about as much CPU as the
    model step, so running it in workers overlaps the two. Each worker loads the segment
    cache itself instead of receiving ~400 MB pickled from the parent.
    """

    def __init__(self, feature, train_ids, labels, weights, batch, seed):
        self.feature, self.train_ids, self.labels = feature, train_ids, labels
        self.weights, self.batch, self.seed = weights, batch, seed

    def __iter__(self):
        torch.set_num_threads(1)
        info = torch.utils.data.get_worker_info()
        rng = np.random.default_rng([self.seed, info.id if info else 0])
        seg = load_segments()
        while True:
            ids = rng.choice(self.train_ids, size=self.batch, p=self.weights)
            feats = compute(self.feature, augment(place(seg, ids, rng), rng)).unsqueeze(1)
            yield feats, torch.from_numpy(self.labels[ids])


def feats_device(model):
    return next(model.parameters()).device


def to_device(feats, model):
    dev = feats_device(model)
    return feats.to(dev) if dev.type == "cuda" else feats.to(memory_format=torch.channels_last)


def evaluate(model, feature, segments, ids, labels, unk_idx, batch=512) -> dict:
    model.eval()
    preds = []
    with torch.no_grad():
        for s in range(0, len(ids), batch):
            feats = compute(feature, place(segments, ids[s:s + batch], None)).unsqueeze(1)
            preds.append(model(to_device(feats, model)).argmax(1).cpu().numpy())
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
    p.add_argument("--arch", choices=("dscnn", "tcresnet8", "bcresnet1"), default="dscnn")
    p.add_argument("--suffix", default="", help="appended to the model directory (e.g. _e45 for longer runs)")
    p.add_argument("--tier", type=int, required=True)
    p.add_argument("--epochs", type=int, default=15)
    p.add_argument("--steps", type=int, default=200)
    p.add_argument("--batch", type=int, default=128)
    p.add_argument("--unk-share", type=float, default=0.15)
    p.add_argument("--seed", type=int, default=0)
    # 4 physical cores: model math on 4 threads, batch preparation in 2 single-thread workers.
    p.add_argument("--threads", type=int, default=4)
    p.add_argument("--workers", type=int, default=3)
    args = p.parse_args()

    disable_power_throttling()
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

    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = build(args.arch, len(classes), mean, std, DIMS[args.feature]).to(device)
    if device == "cpu":
        model = model.to(memory_format=torch.channels_last)  # ~2x faster depthwise convs on CPU
    opt = torch.optim.AdamW(model.parameters(), lr=3e-3, weight_decay=1e-4)
    total = args.epochs * args.steps
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: 0.5 * (1 + math.cos(math.pi * s / total)))

    # v1 DS-CNN keeps its original layout; everything else is grouped by corpus version.
    name = f"{args.arch}_{args.feature}_t{tier}{args.suffix}"
    out_dir = REPO / "models" / (f"kws_{args.feature}_t{tier}" if corpus() == "v1" and args.arch == "dscnn"
                                 else f"{corpus()}/{name}")
    out_dir.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    stream = iter(torch.utils.data.DataLoader(
        BatchStream(args.feature, train_ids, labels, w, args.batch, args.seed),
        batch_size=None, num_workers=args.workers, prefetch_factor=4, persistent_workers=True))
    for epoch in range(args.epochs):
        model.train()
        running = 0.0
        for _ in range(args.steps):
            feats, y = next(stream)
            loss = F.cross_entropy(model(to_device(feats, model)), y.to(feats_device(model)), label_smoothing=0.05)
            opt.zero_grad(); loss.backward(); opt.step(); sched.step()
            running += loss.item()
        print(f"epoch {epoch + 1:3d} loss={running / args.steps:.3f} {time.time() - t0:.0f}s", flush=True)
        if epoch % 5 == 4 or epoch == args.epochs - 1:
            ev = evaluate(model, args.feature, seg, test_ids, labels, unk_idx)
            print(f"epoch {epoch + 1:3d} loss={running / args.steps:.3f} test={ev} {time.time() - t0:.0f}s", flush=True)

    metrics = {"arch": args.arch, "corpus": corpus(), "feature": args.feature, "tier": tier, "classes": len(classes),
               "params": sum(p.numel() for p in model.parameters()),
               "train_seconds": round(time.time() - t0, 1),
               "test": evaluate(model, args.feature, seg, test_ids, labels, unk_idx)}
    model = model.to(memory_format=torch.contiguous_format)
    model = model.cpu()
    torch.save({"state": model.state_dict(), "classes": classes, "feature": args.feature, "arch": args.arch,
                "mean": mean, "std": std}, out_dir / "model.pt")
    (out_dir / "classes.txt").write_text("\n".join(classes) + "\n", encoding="utf-8")
    (out_dir / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    # Calibration windows for int8 quantization (clean, centred, from train split).
    calib_ids = rng.choice(train_ids, size=512, replace=False)
    np.save(out_dir / "calib.npy", compute(args.feature, place(seg, calib_ids, None)).unsqueeze(1).numpy())
    print(json.dumps(metrics))


if __name__ == "__main__":
    main()
