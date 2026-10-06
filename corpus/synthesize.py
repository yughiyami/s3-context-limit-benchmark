"""Synthesizes the TTS corpus offline with Windows OneCore voices (es-MX Raul / Sabina).

  data/tts/words/<voice>/<variant>/<rank>_<word>.wav   isolated words: CNN training material
  data/tts/sentences/<voice>/<utt_id>.wav               full utterances: context evaluation
  data/tts/manifest.jsonl                               one row per WAV

Existing WAVs are kept, so an interrupted run can be resumed.
"""

import argparse
import json
import subprocess
import wave
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
VOICES = ("Raul", "Sabina")
# (name, rate, pitch): prosody variants give the word classifiers some speaker-rate spread.
WORD_VARIANTS = (("base", "0%", "+0%"), ("slow_low", "-15%", "-5%"), ("fast_high", "+15%", "+5%"))


def ssml(text: str, rate: str = "0%", pitch: str = "+0%") -> str:
    return ("<speak version='1.0' xmlns='http://www.w3.org/2001/10/synthesis' xml:lang='es-MX'>"
            f"<prosody rate='{rate}' pitch='{pitch}'>{escape(text)}</prosody></speak>")


def build_jobs(text_dir: Path, out_dir: Path) -> list[dict]:
    jobs = []
    vocab_lines = (text_dir / "vocabulary.tsv").read_text(encoding="utf-8").splitlines()[1:]
    for line in vocab_lines:
        rank, word, _, tier = line.split("\t")
        for voice in VOICES:
            for variant, rate, pitch in WORD_VARIANTS:
                path = out_dir / "words" / voice.lower() / variant / f"{int(rank):04d}_{word}.wav"
                jobs.append({"kind": "word", "path": path, "voice": voice, "ssml": ssml(word, rate, pitch),
                             "meta": {"word": word, "rank": int(rank), "tier": int(tier), "variant": variant}})
    for line in (text_dir / "utterances.jsonl").read_text(encoding="utf-8").splitlines():
        u = json.loads(line)
        for voice in VOICES:
            path = out_dir / "sentences" / voice.lower() / f"{u['id']}.wav"
            jobs.append({"kind": "sentence", "path": path, "voice": voice, "ssml": ssml(u["text"]),
                         "meta": {"utt_id": u["id"], "text": u["text"], "tier": u["tier"]}})
    return jobs


def run_tts(jobs: list[dict], out_dir: Path) -> None:
    pending = [j for j in jobs if not j["path"].exists()]
    print(f"jobs={len(jobs)} pending={len(pending)}")
    if not pending:
        return
    tsv = out_dir / "_jobs.tsv"
    with open(tsv, "w", encoding="utf-8", newline="\n") as f:
        for j in pending:
            f.write(f"{j['path'].resolve()}\t{j['voice']}\t{j['ssml']}\n")
    subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
                    str(ROOT / "tts_onecore.ps1"), "-Jobs", str(tsv.resolve())], check=True)
    tsv.unlink()


def write_manifest(jobs: list[dict], out_dir: Path) -> None:
    with open(out_dir / "manifest.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for j in jobs:
            with wave.open(str(j["path"]), "rb") as w:
                assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (16000, 1, 2), j["path"]
                seconds = w.getnframes() / w.getframerate()
            row = {"kind": j["kind"], "path": j["path"].relative_to(REPO).as_posix(), "voice": j["voice"].lower(),
                   "seconds": round(seconds, 3), **j["meta"]}
            f.write(json.dumps(row, ensure_ascii=False) + "\n")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", type=Path, default=ROOT / "text")
    parser.add_argument("--out", type=Path, default=REPO / "data" / "tts")
    parser.add_argument("--limit", type=int, default=0, help="only the first N jobs (smoke test)")
    args = parser.parse_args()

    args.out.mkdir(parents=True, exist_ok=True)
    jobs = build_jobs(args.text, args.out)
    if args.limit:
        jobs = jobs[:args.limit]
    run_tts(jobs, args.out)
    write_manifest(jobs, args.out)
    print(f"manifest: {args.out / 'manifest.jsonl'}")


if __name__ == "__main__":
    main()
