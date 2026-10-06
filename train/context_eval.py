"""How much fraud context survives as the vocabulary shrinks and recognition errors pile up.

For every trained word classifier (front-end x tier) and every test sentence (both TTS voices):
  full    reference text, whole vocabulary (ceiling)
  oracle  reference text with out-of-tier words replaced by <unk> (vocabulary loss only)
  asr     words recognized by the classifier on oracle word segments (vocabulary + recognition loss)

The fraud-context detector is a bag-of-words logistic regression, retrained per tier on the
train sentences' tier-restricted reference text, so each tier gets its best possible detector.

  .venv/Scripts/python train/context_eval.py
"""

import json
from collections import defaultdict

import numpy as np
import torch
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, precision_score, recall_score

from data import REPO, load_segments, split_of, utterance_groups, vocabulary
from export_espdl import load
from features import compute
from train_kws import UNK, place

RISK_LABELS = {"REQUEST_CREDENTIAL", "REQUEST_CODE", "REQUEST_MONEY", "REQUEST_REMOTE_ACCESS"}


def fraud_truth(u: dict):
    """True/False when the source says so; None when the sentence has no usable label."""
    if isinstance(u.get("concern"), bool):
        return u["concern"]
    if isinstance(u.get("labels"), list):
        return bool(RISK_LABELS & set(u["labels"]))
    return None


def restrict(words: list[str], allowed: set[str]) -> str:
    return " ".join(w if w in allowed else UNK for w in words)


def detector_scores(train_texts, train_y, test_texts, test_y) -> dict:
    vec = CountVectorizer(token_pattern=r"[^ ]+", ngram_range=(1, 2), binary=True)
    clf = LogisticRegression(max_iter=2000, class_weight="balanced", C=1.0)
    clf.fit(vec.fit_transform(train_texts), train_y)
    pred = clf.predict(vec.transform(test_texts))
    return {"f1": float(f1_score(test_y, pred)), "precision": float(precision_score(test_y, pred, zero_division=0)),
            "recall": float(recall_score(test_y, pred))}


def recognize(model_dir, seg, ids) -> list[str]:
    model, ckpt = load(model_dir)
    classes = ckpt["classes"]
    out = []
    with torch.no_grad():
        for s in range(0, len(ids), 512):
            feats = compute(ckpt["feature"], place(seg, ids[s:s + 512], None)).unsqueeze(1)
            out += [classes[i] for i in model(feats).argmax(1).tolist()]
    return out


def main() -> None:
    utts = {json.loads(l)["id"]: json.loads(l) for l in (REPO / "corpus" / "text" / "utterances.jsonl").read_text(encoding="utf-8").splitlines()}
    groups = utterance_groups()
    labelled = {uid: u for uid, u in utts.items() if fraud_truth(u) is not None}
    train_u = [u for uid, u in labelled.items() if split_of(groups[uid]) == "train"]
    test_u = [u for uid, u in labelled.items() if split_of(groups[uid]) == "test"]
    vocab = vocabulary()

    seg = load_segments()
    test_ids = np.array([i for i in range(len(seg)) if seg.splits[i] == "test" and seg.utt_ids[i] in labelled])
    keys = [(seg.utt_ids[i], seg.voices[i]) for i in test_ids]
    test_keys = sorted(set(keys))
    test_y = [fraud_truth(utts[uid]) for uid, _ in test_keys]
    train_y = [fraud_truth(u) for u in train_u]
    print(f"labelled sentences: train={len(train_u)} test={len(test_u)} "
          f"(test fraud share={np.mean([fraud_truth(u) for u in test_u]):.2f}); test renditions={len(test_keys)}")

    full = detector_scores([" ".join(u["words"]) for u in train_u], train_y,
                           [" ".join(utts[uid]["words"]) for uid, _ in test_keys], test_y)
    results = {"full": full, "models": {}}
    print("full vocabulary:", full)

    for model_dir in sorted(p.parent for p in (REPO / "models").glob("kws_*/model.pt")):
        metrics = json.loads((model_dir / "metrics.json").read_text(encoding="utf-8"))
        allowed = set(vocab[:metrics["tier"]])
        train_texts = [restrict(u["words"], allowed) for u in train_u]
        oracle = detector_scores(train_texts, train_y,
                                 [restrict(utts[uid]["words"], allowed) for uid, _ in test_keys], test_y)
        recognized = defaultdict(list)
        for key, word in zip(keys, recognize(model_dir, seg, test_ids)):
            recognized[key].append(word)
        asr = detector_scores(train_texts, train_y, [" ".join(recognized[k]) for k in test_keys], test_y)
        oov = float(np.mean([w not in allowed for uid, _ in test_keys for w in utts[uid]["words"]]))
        results["models"][model_dir.name] = {"feature": metrics["feature"], "tier": metrics["tier"],
                                             "oov_rate": oov, "word_acc": metrics["test"]["acc"],
                                             "oracle": oracle, "asr": asr}
        print(f"{model_dir.name:22s} oov={oov:.2f} word_acc={metrics['test']['acc']:.3f} "
              f"F1 oracle={oracle['f1']:.3f} asr={asr['f1']:.3f}", flush=True)

    out = REPO / "results" / "context_eval.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(results, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
