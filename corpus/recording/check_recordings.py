"""Level C: validate the recordings and split each one into turns.

Put every recorded file in one folder (any common format: wav, m4a, mp3, ogg; any sample rate).
For each file listed in kit/plan.json this script:
  1. converts it to 16 kHz mono,
  2. finds the turns by splitting at pauses of at least --min_pause seconds,
  3. checks that the number of turns matches the sheet, and writes the turns as WAV files,
  4. writes a manifest (level C) with the reference text of each turn.

  python corpus/recording/check_recordings.py --rec <folder with the recordings> --out data/level_c
A report lists missing files and files whose turn count does not match (re-record or fix by hand).
"""

import argparse
import json
import subprocess
from pathlib import Path

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parents[2]
KIT = Path(__file__).resolve().parent / "kit"
SR = 16000


def load(path: Path) -> np.ndarray:
    import imageio_ffmpeg

    out = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-hide_banner", "-loglevel", "error", "-i", str(path),
                          "-ac", "1", "-ar", str(SR), "-f", "s16le", "pipe:1"], capture_output=True, check=True).stdout
    return np.frombuffer(out, dtype="<i2").astype(np.float32) / 32768.0


def split_turns(x: np.ndarray, min_pause: float, floor_db: float = 35.0) -> list[tuple[int, int]]:
    """Speech regions separated by pauses of at least min_pause seconds (energy-based, 10 ms frames)."""
    hop = SR // 100
    n = len(x) // hop
    if n == 0:
        return []
    db = 20 * np.log10(np.sqrt(np.mean(x[: n * hop].reshape(n, hop) ** 2, axis=1)) + 1e-6)
    active = db > db.max() - floor_db
    regions, start, silent = [], None, 0
    for i, a in enumerate(active):
        if a:
            if start is None:
                start = i
            silent = 0
        elif start is not None:
            silent += 1
            if silent >= min_pause * 100:
                regions.append((start, i - silent + 1))
                start, silent = None, 0
    if start is not None:
        regions.append((start, n))
    pad = int(0.15 * SR)  # keep a little context around each turn
    return [(max(0, s * hop - pad), min(len(x), e * hop + pad)) for s, e in regions if (e - s) >= 20]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rec", required=True)
    ap.add_argument("--out", default=str(ROOT / "data" / "level_c"))
    ap.add_argument("--min_pause", type=float, default=1.2)
    a = ap.parse_args()
    plan = json.loads((KIT / "plan.json").read_text(encoding="utf-8"))
    dialogues = {json.loads(l)["id"]: json.loads(l) for l in
                 (ROOT / "corpus" / "text" / "dialogues.jsonl").read_text(encoding="utf-8").splitlines()}
    rec, out = Path(a.rec), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    found = {p.stem: p for p in rec.iterdir() if p.is_file()}
    missing, mismatched, rows = [], [], []
    for item in plan:
        stem = Path(item["file"]).stem
        if stem not in found:
            missing.append(item["file"])
            continue
        x = load(found[stem])
        regions = split_turns(x, a.min_pause)
        d = dialogues[item["dialogue"]]
        own = [(i, t) for i, t in enumerate(d["turns"], 1) if t["speaker"] == item["role"]]
        if len(regions) != len(own):
            mismatched.append(f"{item['file']}: {len(regions)} turns found, {len(own)} expected")
            continue
        for (s, e), (turn_no, turn) in zip(regions, own):
            wav = out / item["speaker"] / f"{item['dialogue']}_p{item['pass']}_{turn_no:02d}_{item['role']}.wav"
            wav.parent.mkdir(parents=True, exist_ok=True)
            sf.write(wav, x[s:e], SR, subtype="PCM_16")
            rows.append({"wav": str(wav), "text": turn["text"], "duration": round((e - s) / SR, 3),
                         "speaker": item["speaker"], "pair": item["pair"], "pass": item["pass"],
                         "dialogue": item["dialogue"], "turn": turn_no, "role": item["role"]})
    with open(out / "manifest.jsonl", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"ok files: {len(plan) - len(missing) - len(mismatched)} / {len(plan)}; turns written: {len(rows)}")
    print(f"missing: {len(missing)}; turn count mismatch: {len(mismatched)}")
    for m in mismatched[:30]:
        print("  MISMATCH", m)


if __name__ == "__main__":
    main()
