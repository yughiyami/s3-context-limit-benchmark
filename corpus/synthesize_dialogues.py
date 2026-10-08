"""Synthesizes the two-person reading scripts turn by turn with the offline OneCore voices.

Two renditions per dialogue so every line is heard in both voices:
  r0: A (caller) = Raul,   B (receiver) = Sabina
  r1: A (caller) = Sabina, B (receiver) = Raul

  data/tts/dialogues/r<k>/<dialogue>_<turn:02d>_<A|B>.wav  (+ .words.tsv word-start cues)
  data/tts/dialogues/manifest.jsonl

Existing WAVs are kept, so an interrupted run can be resumed.
"""

import json
import subprocess
import wave
from pathlib import Path

from synthesize import REPO, ROOT, ssml

RENDITIONS = ({"A": "Raul", "B": "Sabina"}, {"A": "Sabina", "B": "Raul"})


def main() -> None:
    out_dir = REPO / "data" / "tts" / "dialogues"
    out_dir.mkdir(parents=True, exist_ok=True)
    dialogues = [json.loads(l) for l in (ROOT / "text" / "dialogues.jsonl").read_text(encoding="utf-8").splitlines()]

    jobs = []
    for r, voices in enumerate(RENDITIONS):
        for d in dialogues:
            for t, turn in enumerate(d["turns"], 1):
                path = out_dir / f"r{r}" / f"{d['id']}_{t:02d}_{turn['speaker']}.wav"
                jobs.append({"path": path, "voice": voices[turn["speaker"]], "text": turn["text"],
                             "meta": {"dialogue": d["id"], "rendition": r, "turn": t, "speaker": turn["speaker"]}})

    pending = [j for j in jobs if not j["path"].exists()]
    print(f"jobs={len(jobs)} pending={len(pending)}", flush=True)
    if pending:
        tsv = out_dir / "_jobs.tsv"
        with open(tsv, "w", encoding="utf-8", newline="\n") as f:
            for j in pending:
                f.write(f"{j['path'].resolve()}\t{j['voice']}\t{ssml(j['text'])}\n")
        subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
                        str(ROOT / "tts_onecore.ps1"), "-Jobs", str(tsv.resolve())], check=True)
        tsv.unlink()

    with open(out_dir / "manifest.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for j in jobs:
            with wave.open(str(j["path"]), "rb") as w:
                seconds = w.getnframes() / w.getframerate()
            f.write(json.dumps({"path": j["path"].relative_to(REPO).as_posix(), "voice": j["voice"].lower(),
                                "seconds": round(seconds, 3), "text": j["text"], **j["meta"]},
                               ensure_ascii=False) + "\n")
    print("manifest written")


if __name__ == "__main__":
    main()
