"""Phase F1 / T2: build the ~150 h Spanish training subset with its telephone rendition and push it to the Hub.

Designed for a Kaggle CPU session (no GPU quota) but runs anywhere. Idempotent and resumable: every shard is
uploaded as soon as it is complete, and shards already present in the Hub repository are skipped, so a
disconnected session just restarts and continues.

Per utterance (seed derived from its id, see make_telephone.seed_for):
  - with probability --p_tel the telephone chain is applied (codec, band-pass, level), otherwise it stays wideband;
  - the audio is stored as 16 kHz FLAC inside a shard tar;
  - the manifest row keeps text, duration, source and the exact channel config, so it can be regenerated.

Sources (licences allow a CC-BY model; no share-alike data):
  mls     facebook/multilingual_librispeech  spanish/train-*.parquet   CC-BY-4.0
  vox     facebook/voxpopuli                 es/train-*.parquet        CC0
  cv      fsicoli/common_voice_17_0          audio/es/train/*.tar      CC0
  fleurs  google/fleurs                      data/es_419 train          CC-BY-4.0

  python f1/build_subset.py --work /kaggle/temp/f1 --repo <user>/s3-asr-f1-data           # full run
  python f1/build_subset.py --work data/f1/smoke --local_mls data/f0/raw/spanish/test-*.parquet --hours mls=0.05 --no_upload
"""

import argparse
import csv
import glob
import io
import json
import os
import sys
import tarfile
from pathlib import Path

import numpy as np
import soundfile as sf

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_telephone import draw_config, seed_for, telephone  # noqa: E402

SR = 16000
SOURCES = {
    "mls": ("facebook/multilingual_librispeech", "spanish/train-"),
    "vox": ("facebook/voxpopuli", "es/train-"),
    "cv": ("fsicoli/common_voice_17_0", "audio/es/train/"),
    "fleurs": ("google/fleurs", "data/es_419/audio/train"),
}
DEFAULT_HOURS = {"mls": 70.0, "cv": 50.0, "vox": 20.0, "fleurs": 10.0}


def to16k(a, sr):
    if a.ndim > 1:
        a = a.mean(1)
    if sr != SR:
        import soxr

        a = soxr.resample(a, sr, SR)
    return np.clip(a, -1.0, 1.0).astype(np.float32)


# ---------------------------------------------------------------- source iterators: yield (key, audio16k, text)
def iter_parquet(path, src):
    import pyarrow.parquet as pq

    for batch in pq.ParquetFile(path).iter_batches(batch_size=64):
        for r in batch.to_pylist():
            key, text = (r["audio_id"], r["normalized_text"]) if src == "vox" else (r["id"], r["transcript"])
            if not text:
                continue
            a, sr = sf.read(io.BytesIO(r["audio"]["bytes"]), dtype="float32")
            yield f"{src}_{key}".replace(":", "_"), to16k(a, sr), text


def iter_tar(path, sents, src):
    with tarfile.open(path) as tf:
        for m in tf:
            name = os.path.basename(m.name)
            if not m.isfile() or name not in sents:
                continue
            a, sr = sf.read(io.BytesIO(tf.extractfile(m).read()), dtype="float32")
            yield f"{src}_{Path(name).stem}", to16k(a, sr), sents[name]


def remote_files(api, repo, prefix):
    return sorted(f for f in api.list_repo_files(repo, repo_type="dataset") if f.startswith(prefix))


def fetch(repo, filename, work):
    from huggingface_hub import hf_hub_download

    return hf_hub_download(repo, filename, repo_type="dataset", local_dir=os.path.join(work, "raw"))


def source_stream(src, work, local=None):
    """Yields (key, audio, text) for one source, downloading one shard at a time and deleting it after use."""
    if local:
        for p in sorted(glob.glob(local)):
            yield from iter_parquet(p, src)
        return
    from huggingface_hub import HfApi

    api = HfApi()
    repo, prefix = SOURCES[src]
    if src in ("mls", "vox"):
        for f in remote_files(api, repo, prefix):
            if f.endswith(".parquet"):
                p = fetch(repo, f, work)
                yield from iter_parquet(p, src)
                os.remove(p)
    elif src == "cv":
        tsv = fetch(repo, "transcript/es/train.tsv", work)
        with open(tsv, newline="", encoding="utf-8") as fh:
            sents = {r["path"]: r["sentence"] for r in csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE)}
        for f in remote_files(api, repo, prefix):
            p = fetch(repo, f, work)
            yield from iter_tar(p, sents, src)
            os.remove(p)
    elif src == "fleurs":
        tsv = fetch(repo, "data/es_419/train.tsv", work)
        with open(tsv, newline="", encoding="utf-8") as fh:
            sents = {r[1]: r[3] for r in csv.reader(fh, delimiter="\t", quoting=csv.QUOTE_NONE)}
        p = fetch(repo, "data/es_419/audio/train.tar.gz", work)
        yield from iter_tar(p, sents, src)


# ---------------------------------------------------------------- shard writer
class ShardWriter:
    def __init__(self, work, repo, src, shard_utts, upload):
        self.work, self.repo, self.src, self.n, self.upload = Path(work), repo, src, shard_utts, upload
        self.done = set()
        if upload:
            from huggingface_hub import HfApi

            self.api = HfApi()
            self.api.create_repo(repo, repo_type="dataset", private=True, exist_ok=True)
            self.done = {f for f in self.api.list_repo_files(repo, repo_type="dataset") if f.startswith("shards/")}
        self.idx, self.rows, self.hours = 0, [], 0.0
        self._open()

    def _name(self):
        return f"shards/{self.src}-{self.idx:05d}"

    def _open(self):
        self.tmp = self.work / "out" / self._name()
        self.tmp.mkdir(parents=True, exist_ok=True)
        self.rows = []

    def exists(self):
        return f"{self._name()}.tar" in self.done

    def add(self, key, audio, text, cfg):
        rel = f"{key}.flac"
        sf.write(self.tmp / rel, audio, SR, format="FLAC", subtype="PCM_16")
        dur = len(audio) / SR
        self.rows.append({"wav": f"{self._name()}/{rel}", "text": text, "duration": round(dur, 3),
                          "source": self.src, "channel": cfg})
        self.hours += dur / 3600
        if len(self.rows) >= self.n:
            self.flush()

    def flush(self):
        if not self.rows:
            return
        tar_path = self.tmp.with_suffix(".tar")
        with tarfile.open(tar_path, "w") as tf:
            for f in sorted(self.tmp.iterdir()):
                tf.add(f, arcname=f"{self._name()}/{f.name}")
        man_path = self.tmp.with_suffix(".jsonl")
        with open(man_path, "w", encoding="utf-8") as fh:
            for r in self.rows:
                fh.write(json.dumps(r, ensure_ascii=False) + "\n")
        if self.upload:
            for p in (man_path, tar_path):  # manifest first: the tar marks the shard as complete
                self.api.upload_file(path_or_fileobj=str(p), path_in_repo=f"{self._name()}{p.suffix}",
                                     repo_id=self.repo, repo_type="dataset")
            for f in self.tmp.iterdir():
                f.unlink()
            self.tmp.rmdir()
            tar_path.unlink()
        print(f"[{self.src}] shard {self.idx} ({len(self.rows)} utts) done, {self.hours:.2f} h so far", flush=True)
        self.idx += 1
        self._open()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--repo", default="")
    ap.add_argument("--hours", nargs="*", default=[], help="per-source targets, e.g. mls=70 cv=50")
    ap.add_argument("--p_tel", type=float, default=0.7)
    ap.add_argument("--shard_utts", type=int, default=2000)
    ap.add_argument("--local_mls", default="", help="glob of local MLS parquet files (smoke tests)")
    ap.add_argument("--no_upload", action="store_true")
    a = ap.parse_args()
    hours = dict(DEFAULT_HOURS)
    if a.hours:
        hours = {k: float(v) for k, v in (h.split("=") for h in a.hours)}
    upload = not a.no_upload
    assert a.repo or not upload, "--repo is required unless --no_upload"

    for src, target in hours.items():
        w = ShardWriter(a.work, a.repo, src, a.shard_utts, upload)
        skipped = 0
        for key, audio, text in source_stream(src, a.work, a.local_mls if src == "mls" else None):
            if w.hours >= target:
                break
            if w.exists():  # this shard was uploaded by an earlier session: count it and move on
                skipped += 1
                w.hours += len(audio) / SR / 3600
                if skipped >= a.shard_utts:
                    w.idx, skipped = w.idx + 1, 0
                continue
            rng = np.random.default_rng(seed_for(key))
            if rng.random() < a.p_tel:
                cfg = draw_config(rng)
                audio = telephone(audio, cfg)
            else:
                cfg = {"codec": "wideband"}
            w.add(key, audio, text, cfg)
        w.flush()
        print(f"[{src}] finished: {w.hours:.2f} h", flush=True)


if __name__ == "__main__":
    main()
