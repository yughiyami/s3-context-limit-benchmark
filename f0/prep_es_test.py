"""Phase F0: Spanish test sets for reproducing Oído's word error rate.

Downloads only the test splits of Multilingual LibriSpeech (spanish) and FLEURS (es_419), converts them
with Oído's own converters (third_party/oido/train/prep_es.py, so utterance order matches theirs) and
writes, per set, the full manifest plus the 400-utterance subset selected exactly like
oido/eval/eval_external.py: items[:: len // 400][:400]. References with digits are dropped later by
the evaluator's Spanish normalizer, which turns the FLEURS subset into 333 utterances.

Run inside WSL with ~/oido-venv:
  python f0/prep_es_test.py --root /mnt/d/proyectos/proyecto/s3-context-limit-benchmark/data/f0
"""

import argparse
import csv
import glob
import json
import os
import sys

OIDO = "/mnt/d/proyectos/proyecto/third_party/oido"
sys.path.insert(0, os.path.join(OIDO, "train"))
from prep_es import conv_fleurs, conv_parquet  # noqa: E402

SUBSET = 400


def download(raw: str) -> None:
    from huggingface_hub import snapshot_download

    snapshot_download("facebook/multilingual_librispeech", repo_type="dataset",
                      allow_patterns=["spanish/test-*"], local_dir=raw, max_workers=8)
    snapshot_download("google/fleurs", repo_type="dataset",
                      allow_patterns=["data/es_419/audio/test.tar.gz", "data/es_419/test.tsv"],
                      local_dir=raw, max_workers=8)


def write(path: str, rows: list[dict]) -> None:
    with open(path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    a = ap.parse_args()
    raw, out, man = (os.path.join(a.root, d) for d in ("raw", "audio", "manifests"))
    os.makedirs(man, exist_ok=True)
    download(raw)

    mls = []
    for f in sorted(glob.glob(f"{raw}/spanish/test-*.parquet")):  # same shard order as prep_es.convert
        mls += conv_parquet((f, "mls", "test", out))
    sents = {}
    with open(f"{raw}/data/es_419/test.tsv", newline="", encoding="utf-8") as f:
        for r in csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            sents[r[1]] = r[3]
    fleurs = conv_fleurs((f"{raw}/data/es_419/audio/test.tar.gz", "test", sents, out))

    for name, rows in (("mls", mls), ("fleurs", fleurs)):
        write(os.path.join(man, f"test_{name}.jsonl"), rows)
        sub = rows[:: max(1, len(rows) // SUBSET)][:SUBSET]
        write(os.path.join(man, f"test_{name}_400.jsonl"), sub)
        hours = sum(r["duration"] for r in rows) / 3600
        print(f"{name}: {len(rows)} utterances ({hours:.1f} h); subset {len(sub)}", flush=True)


if __name__ == "__main__":
    main()
