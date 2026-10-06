"""Parses reading-script Markdown into JSONL and reports vocabulary growth over the TTS corpus.

  python corpus/parse_dialogues.py corpus/scripts/dialogues_v1.md
"""

import argparse
import json
import re
from pathlib import Path

from build_text_corpus import tokenize

ROOT = Path(__file__).resolve().parent
HEADER_RE = re.compile(r"^## (\w+) \| (fraud|benign|benign_hard) \| (\w+) \| risk_turn=(\d+|none)$")
TURN_RE = re.compile(r"^([AB]): (.+)$")


def parse(path: Path) -> list[dict]:
    dialogues, current = [], None
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if m := HEADER_RE.match(line):
            current = {"id": m[1], "label": m[2], "scenario": m[3],
                       "risk_turn": None if m[4] == "none" else int(m[4]), "turns": []}
            dialogues.append(current)
        elif m := TURN_RE.match(line):
            if current is None:
                raise SystemExit(f"{path}:{n}: turn before any header")
            current["turns"].append({"speaker": m[1], "text": m[2]})
    for d in dialogues:
        if d["risk_turn"] is not None and not 1 <= d["risk_turn"] <= len(d["turns"]):
            raise SystemExit(f"{d['id']}: risk_turn {d['risk_turn']} out of range")
        if (d["label"] == "fraud") != (d["risk_turn"] is not None):
            raise SystemExit(f"{d['id']}: fraud dialogues need risk_turn, benign ones must use none")
    return dialogues


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("scripts", type=Path, nargs="+")
    parser.add_argument("--vocab", type=Path, default=ROOT / "text" / "vocabulary.tsv")
    args = parser.parse_args()

    base = {line.split("\t")[1] for line in args.vocab.read_text(encoding="utf-8").splitlines()[1:]}
    dialogues = [d for p in args.scripts for d in parse(p)]
    words = {w for d in dialogues for t in d["turns"] for w in tokenize(t["text"])}

    out = ROOT / "text" / "dialogues.jsonl"
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        for d in dialogues:
            f.write(json.dumps(d, ensure_ascii=False) + "\n")

    labels = {k: sum(d["label"] == k for d in dialogues) for k in ("fraud", "benign", "benign_hard")}
    n_tokens = sum(len(tokenize(t["text"])) for d in dialogues for t in d["turns"])
    print(f"dialogues={len(dialogues)} {labels} turns={sum(len(d['turns']) for d in dialogues)} tokens={n_tokens}")
    print(f"dialogue vocabulary={len(words)} new_vs_tts_corpus={len(words - base)} "
          f"combined={len(base | words)} (tts corpus alone={len(base)})")
    print(f"written: {out}")


if __name__ == "__main__":
    main()
