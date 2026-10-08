"""Word segments for the word-classifier back-end, cut from the TTS corpus.

Two segment kinds:
  isolated  - one word per file (data/tts/words), always in the train split: it plays the
              role of the enrollment dictionary that defines the vocabulary.
  context   - words cut from full sentences (data/tts/sentences) using the engine word-start
              cues; split train/test by sentence family so near-duplicate sentences never
              straddle the split.
"""

import hashlib
import json
import os
import sys
import wave
from dataclasses import dataclass
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "corpus"))
from build_text_corpus import tokenize  # noqa: E402

SAMPLE_RATE = 16000
TEST_PERCENT = 20


def corpus() -> str:
    """Corpus version from S3B_CORPUS (v1: TTS sentences; v2: + two-person dialogues).

    An environment variable rather than a module global, so DataLoader worker processes
    (spawned on Windows) see the same choice as the parent.
    """
    return os.environ.get("S3B_CORPUS", "v1")


def cache_path():
    return REPO / "data" / ("segments.npz" if corpus() == "v1" else f"segments_{corpus()}.npz")


@dataclass
class Segments:
    audio: np.ndarray      # concatenated int16 samples
    offsets: np.ndarray    # (n + 1,) start offsets into audio
    words: list[str]
    kinds: list[str]       # isolated | context
    splits: list[str]      # train | test
    utt_ids: list[str]     # "" for isolated words
    voices: list[str]

    def __len__(self) -> int:
        return len(self.words)

    def get(self, i: int) -> np.ndarray:
        return self.audio[self.offsets[i]:self.offsets[i + 1]]


def read_wav(path: Path) -> np.ndarray:
    with wave.open(str(path), "rb") as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype="<i2")


def speech_bounds(x: np.ndarray, floor_db: float = 35.0, hop: int = 160) -> tuple[int, int]:
    """First and last sample of frames within floor_db of the loudest 10 ms frame."""
    n = len(x) // hop
    if n == 0:
        return 0, len(x)
    rms = np.sqrt(np.mean(x[:n * hop].astype(np.float64).reshape(n, hop) ** 2, axis=1))
    db = 20 * np.log10(rms + 1.0)
    active = np.flatnonzero(db > db.max() - floor_db)
    return int(active[0] * hop), int(min(len(x), (active[-1] + 1) * hop))


def read_cues(path: Path) -> list[tuple[float, str]]:
    cues = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            start, text = line.split("\t", 1)
            cues.append((float(start), text))
    return cues


def split_of(group: str) -> str:
    bucket = int(hashlib.md5(group.encode("utf-8")).hexdigest(), 16) % 100
    return "test" if bucket < TEST_PERCENT else "train"


def utterance_groups() -> dict[str, str]:
    groups = {}
    for line in (REPO / "corpus" / "text" / "utterances.jsonl").read_text(encoding="utf-8").splitlines():
        u = json.loads(line)
        sid = str(u["source_id"] or u["id"])
        family = sid.rsplit(".", 1)[0] if "." in sid else sid
        groups[u["id"]] = f"{u['source_file']}:{family}"
    return groups


def build_segments() -> Segments:
    manifest = [json.loads(l) for l in (REPO / "data" / "tts" / "manifest.jsonl").read_text(encoding="utf-8").splitlines()]
    groups = utterance_groups()
    pieces, words, kinds, splits, utt_ids, voices = [], [], [], [], [], []
    margin = int(0.03 * SAMPLE_RATE)
    stats = {"context_ok": 0, "context_skipped": 0}

    def add_context(x, cue_path, split, utt_id, voice):
        """Cuts one segment per word, from its start cue to the next word's start cue."""
        cues = read_cues(cue_path)
        _, speech_end = speech_bounds(x)
        for i, (start, text) in enumerate(cues):
            toks = tokenize(text)
            a = int(start * SAMPLE_RATE)
            b = int(cues[i + 1][0] * SAMPLE_RATE) if i + 1 < len(cues) else speech_end
            if len(toks) != 1 or b - a < int(0.05 * SAMPLE_RATE):
                stats["context_skipped"] += 1
                continue
            pieces.append(x[a:b + margin])
            words.append(toks[0]); kinds.append("context"); splits.append(split)
            utt_ids.append(utt_id); voices.append(voice)
            stats["context_ok"] += 1

    if corpus() == "v2":  # isolated words for the whole v2 vocabulary, v1 sentences reused below
        word_rows = [json.loads(l) for l in (REPO / "data" / "tts" / "words_v2" / "manifest.jsonl").read_text(encoding="utf-8").splitlines()]
        manifest = [dict(r, kind="word") for r in word_rows] + [r for r in manifest if r["kind"] == "sentence"]

    for row in manifest:
        x = read_wav(REPO / row["path"])
        if row["kind"] == "word":
            a, b = speech_bounds(x)
            pieces.append(x[max(0, a - margin):b + margin])
            words.append(row["word"]); kinds.append("isolated"); splits.append("train")
            utt_ids.append(""); voices.append(row["voice"])
            continue

        add_context(x, REPO / (row["path"] + ".words.tsv"), split_of(groups[row["utt_id"]]), row["utt_id"], row["voice"])

    if corpus() == "v2":
        dsplit = json.loads((REPO / "corpus" / "text" / "dialogue_split.json").read_text(encoding="utf-8"))
        for line in (REPO / "data" / "tts" / "dialogues" / "manifest.jsonl").read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            key = f"{row['dialogue']}:r{row['rendition']}:{row['turn']:02d}"
            add_context(read_wav(REPO / row["path"]), REPO / (row["path"] + ".words.tsv"),
                        dsplit[row["dialogue"]], key, row["voice"])

    offsets = np.zeros(len(pieces) + 1, dtype=np.int64)
    offsets[1:] = np.cumsum([len(p) for p in pieces])
    print(f"segments={len(pieces)} {stats}")
    return Segments(np.concatenate(pieces), offsets, words, kinds, splits, utt_ids, voices)


def load_segments(rebuild: bool = False) -> Segments:
    cache = cache_path()
    if cache.exists() and not rebuild:
        z = np.load(cache, allow_pickle=False)
        meta = json.loads(str(z["meta"]))
        return Segments(z["audio"], z["offsets"], *(meta[k] for k in ("words", "kinds", "splits", "utt_ids", "voices")))
    seg = build_segments()
    meta = {"words": seg.words, "kinds": seg.kinds, "splits": seg.splits, "utt_ids": seg.utt_ids, "voices": seg.voices}
    np.savez(cache, audio=seg.audio, offsets=seg.offsets, meta=np.array(json.dumps(meta, ensure_ascii=False)))
    return seg


def vocabulary() -> list[str]:
    name = "vocabulary.tsv" if corpus() == "v1" else f"vocabulary_{corpus()}.tsv"
    lines = (REPO / "corpus" / "text" / name).read_text(encoding="utf-8").splitlines()[1:]
    return [l.split("\t")[1] for l in lines]


if __name__ == "__main__":
    seg = load_segments(rebuild=True)
    lens = np.diff(seg.offsets) / SAMPLE_RATE
    for kind in ("isolated", "context"):
        for split in ("train", "test"):
            idx = [i for i in range(len(seg)) if seg.kinds[i] == kind and seg.splits[i] == split]
            if idx:
                print(f"{kind:8s} {split:5s} n={len(idx):6d} dur mean={lens[idx].mean():.2f}s "
                      f"p95={np.percentile(lens[idx], 95):.2f}s max={lens[idx].max():.2f}s")
