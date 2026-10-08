"""Isolated-word TTS for every corpus-v2 vocabulary word.

Words already synthesized for v1 (data/tts/words) are reused; new words go to
data/tts/words_v2/<voice>/<variant>/<word>.wav. Writes data/tts/words_v2/manifest.jsonl
covering the whole v2 vocabulary.
"""

import json
import subprocess
import wave

from synthesize import REPO, ROOT, VOICES, WORD_VARIANTS, ssml


def main() -> None:
    out_dir = REPO / "data" / "tts" / "words_v2"
    out_dir.mkdir(parents=True, exist_ok=True)
    existing = {}
    for line in (REPO / "data" / "tts" / "manifest.jsonl").read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        if row["kind"] == "word":
            existing[(row["word"], row["voice"], row["variant"])] = row["path"]

    vocab = [l.split("\t")[1] for l in (ROOT / "text" / "vocabulary_v2.tsv").read_text(encoding="utf-8").splitlines()[1:]]
    jobs, rows = [], []
    for word in vocab:
        for voice in VOICES:
            for variant, rate, pitch in WORD_VARIANTS:
                key = (word, voice.lower(), variant)
                if key in existing:
                    rows.append({"path": existing[key], "word": word, "voice": voice.lower(), "variant": variant})
                    continue
                path = out_dir / voice.lower() / variant / f"{word}.wav"
                rows.append({"path": path.relative_to(REPO).as_posix(), "word": word, "voice": voice.lower(), "variant": variant})
                if not path.exists():
                    jobs.append((path, voice, ssml(word, rate, pitch)))

    print(f"words={len(vocab)} clips={len(rows)} to_synthesize={len(jobs)}", flush=True)
    if jobs:
        tsv = out_dir / "_jobs.tsv"
        with open(tsv, "w", encoding="utf-8", newline="\n") as f:
            for path, voice, text in jobs:
                f.write(f"{path.resolve()}\t{voice}\t{text}\n")
        subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
                        str(ROOT / "tts_onecore.ps1"), "-Jobs", str(tsv.resolve())], check=True)
        tsv.unlink()

    with open(out_dir / "manifest.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for row in rows:
            with wave.open(str(REPO / row["path"]), "rb") as w:
                assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (16000, 1, 2), row["path"]
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print("manifest written")


if __name__ == "__main__":
    main()
