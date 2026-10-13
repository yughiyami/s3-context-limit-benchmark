"""Online fraud-context detection on the held-out two-person dialogues (corpus v2).

After every turn the detector sees everything said so far and decides fraud / not fraud.
Training prefixes come from the train dialogues; a prefix is positive only from the dialogue's
risk_turn on (before that the call has not yet shown fraudulent intent).

Conditions per word classifier (arch x front-end x tier):
  full    reference words, whole vocabulary (ceiling, tier-independent)
  oracle  reference words, out-of-tier words -> <unk> (vocabulary loss only)
  asr     words recognized by the classifier on oracle word segments (vocabulary + recognition)

Metrics over test dialogue renditions (49 dialogues x 2 voice assignments):
  F1 of "alarm raised at any turn" vs fraud label, with a 95% bootstrap CI over dialogues;
  false-alarm rate on benign and on benign_hard calls; detection delay = alarm turn - risk_turn.

  S3B_CORPUS=v2 .venv/Scripts/python train/dialogue_eval.py
"""

import json
import os
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import torch
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression

from data import REPO, load_segments, vocabulary

sys.path.insert(0, str(REPO / "corpus"))
from build_text_corpus import tokenize  # noqa: E402
from features import compute  # noqa: E402
from models import build  # noqa: E402
from train_kws import UNK, place  # noqa: E402

THRESHOLD = 0.5
BOOTSTRAP = 2000


def load_dialogues():
    dialogues = {json.loads(l)["id"]: json.loads(l) for l in (REPO / "corpus" / "text" / "dialogues.jsonl").read_text(encoding="utf-8").splitlines()}
    split = json.loads((REPO / "corpus" / "text" / "dialogue_split.json").read_text(encoding="utf-8"))
    return dialogues, split


def prefixes(turn_words: list[list[str]]) -> list[str]:
    out, acc = [], []
    for words in turn_words:
        acc += words
        out.append(" ".join(acc))
    return out


def restrict(words, allowed):
    return [w if w in allowed else UNK for w in words]


def train_detector(dialogues, split, allowed):
    texts, labels = [], []
    for d in dialogues.values():
        if split[d["id"]] != "train":
            continue
        turns = [restrict(tokenize(t["text"]), allowed) if allowed else tokenize(t["text"]) for t in d["turns"]]
        for t, text in enumerate(prefixes(turns), 1):
            texts.append(text)
            labels.append(int(d["label"] == "fraud" and t >= d["risk_turn"]))
    vec = CountVectorizer(token_pattern=r"[^ ]+", ngram_range=(1, 2), binary=True, min_df=2)
    clf = LogisticRegression(max_iter=3000, class_weight="balanced", C=0.5)
    clf.fit(vec.fit_transform(texts), labels)
    return vec, clf


def run_detector(vec, clf, turn_words: list[list[str]]) -> int | None:
    """First 1-based turn whose prefix crosses the threshold, or None."""
    probs = clf.predict_proba(vec.transform(prefixes(turn_words)))[:, 1]
    hits = np.flatnonzero(probs >= THRESHOLD)
    return int(hits[0]) + 1 if len(hits) else None


def score(records: list[dict], rng: np.random.Generator) -> dict:
    def f1(recs):
        tp = sum(r["fraud"] and r["alarm"] is not None for r in recs)
        fp = sum(not r["fraud"] and r["alarm"] is not None for r in recs)
        fn = sum(r["fraud"] and r["alarm"] is None for r in recs)
        return 2 * tp / max(1, 2 * tp + fp + fn)

    by_dialogue = defaultdict(list)
    for r in records:
        by_dialogue[r["dialogue"]].append(r)
    keys = list(by_dialogue)
    boots = [f1([r for k in rng.choice(keys, len(keys)) for r in by_dialogue[k]]) for _ in range(BOOTSTRAP)]
    delays = [r["alarm"] - r["risk_turn"] for r in records if r["fraud"] and r["alarm"] is not None]
    fa = lambda label: float(np.mean([r["alarm"] is not None for r in records if r["label"] == label]))
    return {"f1": f1(records), "f1_ci95": [float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))],
            "recall": float(np.mean([r["alarm"] is not None for r in records if r["fraud"]])),
            "false_alarm_benign": fa("benign"), "false_alarm_benign_hard": fa("benign_hard"),
            "delay_median": float(np.median(delays)) if delays else None,
            "early_alarms": int(sum(d < 0 for d in delays))}


def evaluate_condition(dialogues, split, vec, clf, turn_words_of) -> list[dict]:
    records = []
    for d in dialogues.values():
        if split[d["id"]] != "test":
            continue
        for r in (0, 1):
            records.append({"dialogue": d["id"], "rendition": r, "label": d["label"], "fraud": d["label"] == "fraud",
                            "risk_turn": d["risk_turn"], "alarm": run_detector(vec, clf, turn_words_of(d, r))})
    return records


def recognize(model_dir: Path, seg, ids) -> list[str]:
    ckpt = torch.load(model_dir / "model.pt", weights_only=False)
    model = build(ckpt["arch"], len(ckpt["classes"]), ckpt["mean"], ckpt["std"], ckpt["mean"].numel())
    model.load_state_dict(ckpt["state"])
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = model.eval().to(device)
    out = []
    with torch.no_grad():
        for s in range(0, len(ids), 1024):
            feats = compute(ckpt["feature"], place(seg, ids[s:s + 1024], None)).unsqueeze(1).to(device)
            out += [ckpt["classes"][i] for i in model(feats).argmax(1).tolist()]
    return out


def recognize_int8(model_dir: Path, seg, ids) -> list[str]:
    """Same int8 graph as the exported .espdl (equalized), simulated by esp-ppq."""
    from esp_ppq.api import espdl_quantize_torch
    from esp_ppq.api.setting import QuantizationSettingFactory
    from esp_ppq.executor import TorchExecutor
    from torch.utils.data import DataLoader

    from export_espdl import load
    from features import DIMS, N_FRAMES

    model, ckpt = load(model_dir)
    calib = torch.from_numpy(np.load(model_dir / "calib.npy"))
    setting = QuantizationSettingFactory.espdl_setting()
    setting.equalization = True
    setting.equalization_setting.iterations = 10
    setting.equalization_setting.value_threshold = 0.4
    graph = espdl_quantize_torch(
        model=model, espdl_export_file=str(model_dir / "_sim.espdl"), calib_dataloader=DataLoader(calib, batch_size=1),
        calib_steps=len(calib), input_shape=[1, 1, N_FRAMES, DIMS[ckpt["feature"]]], target="esp32s3",
        num_of_bits=8, setting=setting, device="cpu", error_report=False, verbose=0)
    executor = TorchExecutor(graph=graph, device="cpu")
    out = []
    for s in range(0, len(ids), 512):
        feats = compute(ckpt["feature"], place(seg, ids[s:s + 512], None)).unsqueeze(1)
        out += [ckpt["classes"][int(executor.forward(inputs=row.unsqueeze(0))[0].argmax())] for row in feats]
    for f in model_dir.glob("_sim.*"):
        f.unlink()
    return out


def recognize_device(model_dir: Path, seg, ids, port: str) -> list[str]:
    """Every word window runs through the ESP32-S3 (packed int8 model); cached per model."""
    from eval_device import run_with_retry
    from s3bench.device import Device

    cache = REPO / "results" / "raw" / f"dialogue_device_{model_dir.name}.json"
    done = json.loads(cache.read_text()) if cache.exists() else {}
    index = {v: int(k) for k, v in json.loads((REPO / "models" / "v2" / "packed_index.json").read_text()).items()}
    model_idx = index[f"{model_dir.name}@int8"]
    ckpt = torch.load(model_dir / "model.pt", weights_only=False)
    with Device(port) as dev:
        for s in range(0, len(ids), 256):
            todo = [k for k in range(s, min(s + 256, len(ids))) if str(k) not in done]
            if not todo:
                continue
            pcm = place(seg, ids[todo], None).numpy().astype(np.int16)
            for k, window in zip(todo, pcm):
                done[str(k)] = run_with_retry(dev, window, ckpt["feature"], k, model_idx)["class"]
            cache.write_text(json.dumps(done))
            print(f"  device {model_dir.name}: {len(done)}/{len(ids)}", flush=True)
    return [ckpt["classes"][done[str(k)]] for k in range(len(ids))]


def main() -> None:
    import argparse

    p = argparse.ArgumentParser()
    p.add_argument("--mode", choices=("float", "int8sim", "device"), default="float")
    p.add_argument("--only", nargs="*", help="model directory names under models/v2")
    p.add_argument("--port", default="auto")
    args = p.parse_args()
    assert os.environ.get("S3B_CORPUS") == "v2", "run with S3B_CORPUS=v2"
    sys.path.insert(0, str(REPO / "host"))
    from train_kws import disable_power_throttling

    disable_power_throttling()  # also blocks idle sleep: a suspend kills the serial link mid-run
    rng = np.random.default_rng(0)
    dialogues, split = load_dialogues()
    vocab = vocabulary()
    seg = load_segments()
    ids = np.array([i for i in range(len(seg)) if seg.kinds[i] == "context" and ":" in seg.utt_ids[i]
                    and split[seg.utt_ids[i].split(":")[0]] == "test"])
    keys = [seg.utt_ids[i] for i in ids]  # "<dialogue>:r<k>:<turn>", in spoken order within a turn

    def reference(d, r, allowed=None):
        turns = [tokenize(t["text"]) for t in d["turns"]]
        return [restrict(w, allowed) for w in turns] if allowed else turns

    results = {"full": None, "models": {}}
    vec, clf = train_detector(dialogues, split, None)
    results["full"] = score(evaluate_condition(dialogues, split, vec, clf, lambda d, r: reference(d, r)), rng)
    print("full:", json.dumps(results["full"]), flush=True)

    oracle_cache = {}
    model_dirs = sorted(p.parent for p in (REPO / "models" / "v2").glob("*/model.pt"))
    if args.only:
        model_dirs = [d for d in model_dirs if d.name in args.only]
    for model_dir in model_dirs:
        metrics = json.loads((model_dir / "metrics.json").read_text(encoding="utf-8"))
        tier = metrics["tier"]
        allowed = set(vocab[:tier])
        if tier not in oracle_cache:
            vec, clf = train_detector(dialogues, split, allowed)
            oracle = score(evaluate_condition(dialogues, split, vec, clf, lambda d, r: reference(d, r, allowed)), rng)
            oracle_cache[tier] = (vec, clf, oracle)
        vec, clf, oracle = oracle_cache[tier]

        turns = defaultdict(list)
        if args.mode == "float":
            words = recognize(model_dir, seg, ids)
        elif args.mode == "int8sim":
            words = recognize_int8(model_dir, seg, ids)
        else:
            words = recognize_device(model_dir, seg, ids, args.port)
        word_acc_dialogues = float(np.mean([w == seg.words[i] for w, i in zip(words, ids)]))
        for key, word in zip(keys, words):
            turns[key].append(word)

        def recognized(d, r):
            return [turns.get(f"{d['id']}:r{r}:{t:02d}", []) for t in range(1, len(d["turns"]) + 1)]

        asr = score(evaluate_condition(dialogues, split, vec, clf, recognized), rng)
        results["models"][model_dir.name] = {"arch": metrics["arch"], "feature": metrics["feature"], "tier": tier,
                                             "word_acc": metrics["test"]["acc"], "word_acc_test_dialogues": word_acc_dialogues,
                                             "oracle": oracle, "asr": asr}
        print(f"{model_dir.name:26s} dialogue_word_acc={word_acc_dialogues:.3f} F1 oracle={oracle['f1']:.3f} "
              f"asr={asr['f1']:.3f} [{asr['f1_ci95'][0]:.2f},{asr['f1_ci95'][1]:.2f}] "
              f"FA benign={asr['false_alarm_benign']:.2f} hard={asr['false_alarm_benign_hard']:.2f} "
              f"delay={asr['delay_median']}", flush=True)

    out = REPO / "results" / ("dialogue_eval.json" if args.mode == "float" else f"dialogue_eval_{args.mode}.json")
    if args.only and out.exists():  # merge partial runs
        merged = json.loads(out.read_text(encoding="utf-8"))
        merged["models"].update(results["models"])
        results = merged
    out.write_text(json.dumps(results, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
