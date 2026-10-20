"""Phase F2: on-board real-time factor versus encoder depth and decoding mode, on the ESP32-S3.

Layer-dropped (untrained) variants: the measured WER is meaningless except for 16 layers, but the compute per
second of audio, and therefore the real-time factor, is exactly what a trained model of that size will cost.
Each configuration is flashed and timed with f0/board_f0.py (Oído file-mode firmware, one core, 240 MHz).
Results are skipped if already present, so the sweep can be resumed.

  .venv/Scripts/python f2/rtf_sweep.py --port COM9
"""

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "f2"
DEPTHS = (16, 12, 10, 8, 6, 4)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", default="COM9")
    ap.add_argument("--clips", type=int, default=0, help="first N F0 board clips (0 = all 12)")
    ap.add_argument("--depths", type=int, nargs="*", default=list(DEPTHS))
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    py = sys.executable
    for depth in a.depths:
        model = ROOT / "models" / "f2" / f"oido_es_L{depth}.tnm"
        if not model.exists():
            subprocess.run([py, str(ROOT / "f2" / "shrink_export.py"), "--layers", str(depth), "--out", str(model)],
                           check=True)
        for mode in ("greedy", "lm"):
            out = OUT / f"rtf_L{depth}_{mode}.json"
            if out.exists():
                continue
            cmd = [py, str(ROOT / "f0" / "board_f0.py"), "--port", a.port, "--model", str(model),
                   "--clips", str(ROOT / "data" / "f0" / "board_clips.json"), "--out", str(out),
                   "--limit", str(a.clips)] + (["--no_lm"] if mode == "greedy" else [])
            print(f"== L{depth} {mode}", flush=True)
            subprocess.run(cmd, check=False)

    rows = []
    for f in sorted(OUT.glob("rtf_L*_*.json")):
        r = json.loads(f.read_text(encoding="utf-8"))
        depth, mode = f.stem.split("_")[1][1:], f.stem.split("_")[2]
        mem = r.get("min_free_psram_internal") or [None, None]
        rows.append((int(depth), mode, r["rtf_mean"], min(c["rtf"] for c in r["clips"]),
                     max(c["rtf"] for c in r["clips"]), mem[0], mem[1], r["audio_s"], r.get("wer_hyp")))
    rows.sort(key=lambda x: (-x[0], x[1]))
    lines = ["| Layers | Decoding | RTF mean | RTF min-max | Min free PSRAM KB | Min free internal KB | Audio s | WER (untrained if < 16) |",
             "|---|---|---|---|---|---|---|---|"]
    for d, m, rtf, lo, hi, ps, it, au, wer in rows:
        lines.append(f"| {d} | {m} | {rtf:.3f} | {lo:.2f}-{hi:.2f} | {ps / 1024 if ps else 0:.0f} | "
                     f"{it / 1024 if it else 0:.0f} | {au:.1f} | {wer:.1f} |")
    (OUT / "rtf_sweep.md").write_text("# On-board RTF sweep (ESP32-S3, one core, 240 MHz)\n\n" + "\n".join(lines) + "\n",
                                      encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
