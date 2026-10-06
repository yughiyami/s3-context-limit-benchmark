"""Character CTC acoustic model: the vocabulary-independent back-end (B2).

The network emits characters every 20 ms; the vocabulary tier only enters at decoding time,
through a lexicon (see decode_ctc.py). Network size is therefore constant across tiers,
unlike the word classifier whose output layer grows with the vocabulary.

Training data: train-split TTS sentences (both voices) plus isolated words, fixed-length
windows of WINDOW_S seconds (zero padded), same augmentation as the word classifier.

  .venv/Scripts/python train/train_ctc.py --feature mfcc13
"""

import argparse
import json
import math
import time

import numpy as np
import torch
import torch.nn.functional as F
from torch import nn

from data import REPO, read_wav, split_of, utterance_groups
from features import DIMS, compute
from train_kws import augment, disable_power_throttling

SAMPLE_RATE = 16000
WINDOW_S = 12.0  # covers 99.3% of TTS sentences (median 7.8 s)
WINDOW_SAMPLES = int(WINDOW_S * SAMPLE_RATE)
ALPHABET = " abcdefghijklmnopqrstuvwxyzáéíóúüñ"  # index 0 is the CTC blank, so chars are 1..N
CHAR_TO_ID = {c: i + 1 for i, c in enumerate(ALPHABET)}


def encode(words: list[str]) -> list[int]:
    return [CHAR_TO_ID[c] for c in " ".join(words) if c in CHAR_TO_ID]


class Block(nn.Module):
    """Depthwise-separable 1D conv with residual; written as 2D (time x 1) for ESP-DL."""

    def __init__(self, width: int, kernel: int):
        super().__init__()
        self.dw = nn.Conv2d(width, width, (kernel, 1), padding=(kernel // 2, 0), groups=width, bias=False)
        self.bn1 = nn.BatchNorm2d(width)
        self.pw = nn.Conv2d(width, width, 1, bias=False)
        self.bn2 = nn.BatchNorm2d(width)

    def forward(self, x):
        y = F.relu(self.bn1(self.dw(x)))
        return F.relu(x + self.bn2(self.pw(y)))


class CharCTC(nn.Module):
    def __init__(self, dims: int, mean: torch.Tensor, std: torch.Tensor, width: int = 128, blocks: int = 8, kernel: int = 9):
        super().__init__()
        self.register_buffer("mean", mean.view(1, 1, 1, -1).float())
        self.register_buffer("std", std.view(1, 1, 1, -1).float())
        # Features as channels: (B, dims, frames, 1). Stride 2 in time -> 20 ms output frames.
        self.stem = nn.Sequential(nn.Conv2d(dims, width, (5, 1), stride=(2, 1), padding=(2, 0), bias=False),
                                  nn.BatchNorm2d(width), nn.ReLU())
        self.blocks = nn.Sequential(*[Block(width, kernel) for _ in range(blocks)])
        self.head = nn.Conv2d(width, len(ALPHABET) + 1, 1)

    def forward(self, feats: torch.Tensor) -> torch.Tensor:
        """feats: (B, 1, frames, dims) -> logits (B, classes, frames/2, 1)."""
        x = ((feats - self.mean) / self.std).permute(0, 3, 2, 1)
        return self.head(self.blocks(self.stem(x)))


def load_examples(split: str) -> list[tuple[np.ndarray, list[int]]]:
    utts = {}
    for line in (REPO / "corpus" / "text" / "utterances.jsonl").read_text(encoding="utf-8").splitlines():
        u = json.loads(line)
        utts[u["id"]] = u
    groups = utterance_groups()
    out = []
    for line in (REPO / "data" / "tts" / "manifest.jsonl").read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        if row["kind"] == "sentence":
            if split_of(groups[row["utt_id"]]) != split:
                continue
            words = utts[row["utt_id"]]["words"]
        elif split == "train":
            words = [row["word"]]
        else:
            continue
        x = read_wav(REPO / row["path"])
        if len(x) <= WINDOW_SAMPLES:
            out.append((x, encode(words)))
    return out


def batch_windows(examples, ids, rng):
    pcm = np.zeros((len(ids), WINDOW_SAMPLES), dtype=np.float32)
    targets, lengths = [], []
    for row, i in enumerate(ids):
        x, t = examples[i]
        off = rng.integers(0, WINDOW_SAMPLES - len(x) + 1) if rng is not None else 0
        pcm[row, off:off + len(x)] = x
        targets += t
        lengths.append(len(t))
    return torch.from_numpy(pcm), torch.tensor(targets), torch.tensor(lengths)


def greedy(logits: torch.Tensor) -> list[str]:
    """logits (B, C, T, 1) -> collapsed character strings."""
    out = []
    for seq in logits.squeeze(-1).argmax(1).tolist():
        chars, prev = [], 0
        for s in seq:
            if s != prev and s != 0:
                chars.append(ALPHABET[s - 1])
            prev = s
        out.append("".join(chars).strip())
    return out


def cer(hyp: str, ref: str) -> float:
    d = list(range(len(ref) + 1))
    for i, h in enumerate(hyp, 1):
        prev, d[0] = d[0], i
        for j, r in enumerate(ref, 1):
            prev, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, prev + (h != r))
    return d[len(ref)] / max(1, len(ref))


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--feature", choices=list(DIMS), required=True)
    p.add_argument("--epochs", type=int, default=40)
    p.add_argument("--steps", type=int, default=150)
    p.add_argument("--batch", type=int, default=16)
    p.add_argument("--threads", type=int, default=4)
    p.add_argument("--seed", type=int, default=0)
    args = p.parse_args()

    disable_power_throttling()
    torch.set_num_threads(args.threads)
    torch.manual_seed(args.seed)
    rng = np.random.default_rng(args.seed)
    train, test = load_examples("train"), load_examples("test")
    print(f"train examples={len(train)} test sentences={len(test)}", flush=True)

    stat_pcm, _, _ = batch_windows(train, rng.choice(len(train), 64, replace=False), rng)
    stat = compute(args.feature, stat_pcm)
    mean, std = stat.mean((0, 1)), stat.std((0, 1)).clamp_min(1e-3)
    model = CharCTC(DIMS[args.feature], mean, std)
    opt = torch.optim.AdamW(model.parameters(), lr=2e-3, weight_decay=1e-4)
    total = args.epochs * args.steps
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1.0, s / 300) * 0.5 * (1 + math.cos(math.pi * s / total)))

    out_dir = REPO / "models" / f"ctc_{args.feature}"
    out_dir.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    eval_ids = np.arange(min(200, len(test)))
    for epoch in range(args.epochs):
        model.train()
        running = 0.0
        for _ in range(args.steps):
            pcm, targets, tlen = batch_windows(train, rng.choice(len(train), args.batch), rng)
            logits = model(compute(args.feature, augment(pcm, rng)).unsqueeze(1))
            logp = logits.squeeze(-1).permute(2, 0, 1).log_softmax(-1)  # (T, B, C)
            ilen = torch.full((len(tlen),), logp.shape[0], dtype=torch.long)
            loss = F.ctc_loss(logp, targets, ilen, tlen, zero_infinity=True)
            opt.zero_grad(); loss.backward()
            nn.utils.clip_grad_norm_(model.parameters(), 5.0)
            opt.step(); sched.step()
            running += loss.item()
        msg = f"epoch {epoch + 1:3d} loss={running / args.steps:.3f} {time.time() - t0:.0f}s"
        if epoch % 5 == 4 or epoch == args.epochs - 1:
            model.eval()
            with torch.no_grad():
                pcm, _, _ = batch_windows(test, eval_ids, None)
                hyps = greedy(model(compute(args.feature, pcm).unsqueeze(1)))
            refs = ["".join(ALPHABET[c - 1] for c in test[i][1]) for i in eval_ids]
            msg += f" test_cer={np.mean([cer(h, r) for h, r in zip(hyps, refs)]):.3f} | {hyps[0]!r} <- {refs[0]!r}"
        print(msg, flush=True)

    torch.save({"state": model.state_dict(), "feature": args.feature, "mean": mean, "std": std,
                "alphabet": ALPHABET, "window_s": WINDOW_S}, out_dir / "model.pt")
    print(f"saved {out_dir / 'model.pt'}")


if __name__ == "__main__":
    main()
