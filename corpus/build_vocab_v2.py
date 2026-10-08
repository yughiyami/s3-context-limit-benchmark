"""Corpus v2: TTS sentences + two-person dialogues, with vocabulary tiers beyond 1121 words.

Dialogue split: deterministic and stratified by label (every 4th dialogue of each label, in id
order, goes to test). The vocabulary is ranked using TRAIN text only (train-split sentences and
train dialogues), so test dialogues are never used to pick words; their unseen words stay OOV.

Outputs:
  corpus/text/dialogue_split.json   dialogue id -> train | test
  corpus/text/vocabulary_v2.tsv     rank, word, doc_freq, tier
"""

import collections
import json
import sys
from pathlib import Path

from build_text_corpus import tokenize

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / "train"))
from data import split_of, utterance_groups  # noqa: E402

TIERS_V2 = (100, 300, 1000, 2000)  # plus "all train words" as the last tier
TEST_EVERY = 4


def dialogue_split(dialogues: list[dict]) -> dict[str, str]:
    split = {}
    for label in sorted({d["label"] for d in dialogues}):
        ids = sorted(d["id"] for d in dialogues if d["label"] == label)
        for i, did in enumerate(ids):
            split[did] = "test" if i % TEST_EVERY == TEST_EVERY - 1 else "train"
    return split


def main() -> None:
    text = ROOT / "text"
    dialogues = [json.loads(l) for l in (text / "dialogues.jsonl").read_text(encoding="utf-8").splitlines()]
    split = dialogue_split(dialogues)
    (text / "dialogue_split.json").write_text(json.dumps(split, indent=2), encoding="utf-8")

    groups = utterance_groups()
    docs = []
    for line in (text / "utterances.jsonl").read_text(encoding="utf-8").splitlines():
        u = json.loads(line)
        if split_of(groups[u["id"]]) == "train":
            docs.append(set(u["words"]))
    for d in dialogues:
        if split[d["id"]] == "train":
            docs += [set(tokenize(t["text"])) for t in d["turns"]]

    df = collections.Counter(w for doc in docs for w in doc)
    ranked = sorted(df, key=lambda w: (-df[w], w))
    with open(text / "vocabulary_v2.tsv", "w", encoding="utf-8", newline="\n") as f:
        f.write("rank\tword\tdoc_freq\ttier\n")
        for i, w in enumerate(ranked):
            tier = next((t for t in TIERS_V2 if i < t), len(ranked))
            f.write(f"{i + 1}\t{w}\t{df[w]}\t{tier}\n")

    test_words = [w for d in dialogues if split[d["id"]] == "test" for t in d["turns"] for w in tokenize(t["text"])]
    vocab = set(ranked)
    labels = collections.Counter((d["label"], split[d["id"]]) for d in dialogues)
    print(f"dialogues: {dict(labels)}")
    print(f"vocabulary_v2: {len(ranked)} train words; tiers {TIERS_V2 + (len(ranked),)}")
    print(f"test dialogue tokens={len(test_words)} OOV vs full train vocab={sum(w not in vocab for w in test_words) / len(test_words):.3f}")
    for t in TIERS_V2 + (len(ranked),):
        top = set(ranked[:t])
        print(f"  tier {t:>5}: test-dialogue token coverage {sum(w in top for w in test_words) / len(test_words):.3f}")


if __name__ == "__main__":
    main()
