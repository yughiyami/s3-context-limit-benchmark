"""Phase F1: telephone versions of the F0 test subsets (MLS 400, FLEURS 400).

Two conditions per subset, with a seed salt ("test") that never occurs in training:
  tel        random training codec (G.711 u/A, AMR-NB, GSM, Opus), band-pass and level
  held_out   the codec reserved for testing (Opus 8 kbps, "audio" mode), never seen in training

Writes FLAC + manifests next to the F0 data, with WSL paths so f1/eval_f1.sh can read them.

  .venv/Scripts/python f1/make_tel_testsets.py
"""

import json
import sys
from pathlib import Path

import numpy as np
import soundfile as sf

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_telephone import TEST_ONLY, draw_config, seed_for, telephone  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
F0 = ROOT / "data" / "f0" / "manifests"
OUT = ROOT / "data" / "f1" / "test"


def to_win(p: str) -> Path:
    return Path(p.replace("/mnt/d/", "D:/"))


def to_wsl(p: Path) -> str:
    return str(p.resolve()).replace("\\", "/").replace("D:/", "/mnt/d/")


def main():
    for subset in ("mls", "fleurs"):
        rows = [json.loads(l) for l in open(F0 / f"test_{subset}_400.jsonl", encoding="utf-8")]
        for cond in ("tel", "held_out"):
            out_rows = []
            for r in rows:
                src = to_win(r["wav"])
                key = f"{subset}:{src.stem}"
                rng = np.random.default_rng(seed_for(key, salt="test"))
                cfg = draw_config(rng, TEST_ONLY[0] if cond == "held_out" else None)
                dst = OUT / cond / subset / (src.stem + ".flac")
                if not dst.exists():
                    x, sr = sf.read(src, dtype="float32")
                    dst.parent.mkdir(parents=True, exist_ok=True)
                    sf.write(dst, telephone(x, cfg), sr, format="FLAC", subtype="PCM_16")
                out_rows.append(dict(r, wav=to_wsl(dst), channel=cfg))
            man = OUT / f"test_{subset}_400_{cond}.jsonl"
            with open(man, "w", encoding="utf-8") as f:
                for r in out_rows:
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")
            print(f"{man.name}: {len(out_rows)} utterances", flush=True)


if __name__ == "__main__":
    main()
