"""Builds the text side of the benchmark corpus from detectar_llamadas/tools/semantic_fraud.

Outputs (committed, text only):
  corpus/text/utterances.jsonl  one row per unique utterance, with its vocabulary tier
  corpus/text/vocabulary.tsv    words ranked by document frequency, with their tier

Vocabulary tiers are nested: tier N holds the N most frequent words, and an utterance
belongs to the smallest tier that contains every one of its words.
"""

import argparse
import collections
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DEFAULT_SOURCE = ROOT.parent.parent / "detectar_llamadas" / "tools" / "semantic_fraud"
TIERS = (50, 100, 200, 300, 500)
WORD_RE = re.compile(r"[a-záéíóúüñ]+")


def tokenize(text: str) -> list[str]:
    return WORD_RE.findall(text.lower())


def extract_texts(row: dict) -> list[str]:
    if isinstance(row.get("text"), str):
        return [row["text"]]
    if isinstance(row.get("fragments"), list):
        return [" ".join(f for f in row["fragments"] if isinstance(f, str))]
    if isinstance(row.get("events"), list):
        return [" ".join(e["text"] for e in row["events"] if isinstance(e.get("text"), str))]
    return []


def concern_of(row: dict):
    if isinstance(row.get("expected_behavior_concern"), bool):
        return row["expected_behavior_concern"]
    return None


def load_utterances(source: Path) -> list[dict]:
    seen: set[str] = set()
    out = []
    for path in sorted(source.glob("*.jsonl")):
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            for text in extract_texts(row):
                text = " ".join(text.split())
                words = tokenize(text)
                key = " ".join(words)
                if not words or key in seen:
                    continue
                seen.add(key)
                labels = row.get("labels")
                out.append({
                    "source_file": path.name,
                    "source_id": row.get("id"),
                    "text": text,
                    "words": words,
                    "concern": concern_of(row),
                    "labels": labels if isinstance(labels, (list, dict)) else None,
                })
    return out


def tier_of(rank: int, n_vocab: int) -> int:
    for t in TIERS:
        if rank < t:
            return t
    return n_vocab


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--out", type=Path, default=ROOT / "text")
    args = parser.parse_args()

    utts = load_utterances(args.source)
    df = collections.Counter(w for u in utts for w in set(u["words"]))
    ranked = sorted(df, key=lambda w: (-df[w], w))
    rank = {w: i for i, w in enumerate(ranked)}
    n_vocab = len(ranked)

    args.out.mkdir(parents=True, exist_ok=True)
    with open(args.out / "vocabulary.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("rank\tword\tdoc_freq\ttier\n")
        for w in ranked:
            f.write(f"{rank[w] + 1}\t{w}\t{df[w]}\t{tier_of(rank[w], n_vocab)}\n")

    tier_counts = collections.Counter()
    with open(args.out / "utterances.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for i, u in enumerate(utts):
            tier = tier_of(max(rank[w] for w in u["words"]), n_vocab)
            tier_counts[tier] += 1
            f.write(json.dumps({"id": f"u{i:04d}", "tier": tier, "n_words": len(u["words"]), **u},
                               ensure_ascii=False) + "\n")

    print(f"utterances={len(utts)} vocabulary={n_vocab}")
    cumulative = 0
    for t in sorted(tier_counts):
        cumulative += tier_counts[t]
        print(f"  tier {t:>4}: {tier_counts[t]:>4} utterances (cumulative {cumulative})")


if __name__ == "__main__":
    main()
