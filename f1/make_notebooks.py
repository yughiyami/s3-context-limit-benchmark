"""Generates the self-contained Kaggle/Colab notebooks of Phase F1 from the current f1/*.py files.

Our GitHub repo is private, so the notebooks embed our scripts as %%writefile cells; Oído (public) is cloned.
  f1/nb_build_data.ipynb   T2: build the telephone subset and push it to the Hub (Kaggle CPU session)
  f1/nb_train.ipynb        T3/T4: fine-tune with hub checkpoints and auto-resume (Kaggle GPU, background commit)

  python f1/make_notebooks.py
"""

import json
from pathlib import Path

F1 = Path(__file__).resolve().parent


def md(text):
    return {"cell_type": "markdown", "metadata": {}, "source": text.strip("\n").splitlines(keepends=True)}


def code(text):
    return {"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
            "source": text.strip("\n").splitlines(keepends=True)}


def embed(name):
    return code(f"%%writefile {name}\n" + (F1 / name).read_text(encoding="utf-8"))


SECRETS = code('''
import os
try:  # Kaggle: Add-ons -> Secrets -> HF_TOKEN
    from kaggle_secrets import UserSecretsClient
    os.environ["HF_TOKEN"] = UserSecretsClient().get_secret("HF_TOKEN")
    PLATFORM = "kaggle"
except ImportError:  # Colab: key icon -> HF_TOKEN
    from google.colab import userdata
    os.environ["HF_TOKEN"] = userdata.get("HF_TOKEN")
    PLATFORM = "colab"
WORK = "/kaggle/temp/f1" if PLATFORM == "kaggle" else "/content/f1"
os.makedirs(WORK, exist_ok=True)
print(PLATFORM, WORK)
''')


def notebook(cells):
    return {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python",
                                                        "name": "python3"}}, "nbformat": 4, "nbformat_minor": 5}


def build_data_nb():
    return notebook([
        md("""
# Phase F1 / T2: Spanish telephone training subset

CPU session is enough (does not use GPU quota). Safe to re-run: shards already on the Hub are skipped.
Before running: add the secret `HF_TOKEN` (write access) and set `DATA_REPO` below.
On Kaggle use **Save Version -> Save & Run All (Commit)** so it runs in the background.
"""),
        code('''
DATA_REPO = "CHANGE_ME/s3-asr-f1-data"   # private Hub dataset repo, created automatically
HOURS = "mls=70 cv=50 vox=20 fleurs=10"
P_TEL = 0.7
'''),
        code("!pip -q install imageio-ffmpeg soxr pyarrow huggingface_hub soundfile scipy"),
        code("# Ubuntu's ffmpeg includes the GSM encoder; harmless if the install fails\n"
             "!apt-get -qq update > /dev/null 2>&1 && apt-get -qq install -y ffmpeg > /dev/null 2>&1; which ffmpeg"),
        SECRETS,
        embed("make_telephone.py"),
        embed("build_subset.py"),
        code('!python build_subset.py --work {WORK} --repo {DATA_REPO} --hours {HOURS} --p_tel {P_TEL}'),
    ])


def build_train_nb():
    return notebook([
        md("""
# Phase F1 / T3-T4: telephone fine-tuning of Oído's Spanish Conformer-CTC

GPU session. Resumable: checkpoints go to the private Hub repo `CKPT_REPO` every 30 minutes and the run starts from
the last one, so a disconnect loses at most 500 steps. On Kaggle: **Save Version -> Save & Run All (Commit)**.
Pilot (T3): set `STEPS = 300` and `MAX_HOURS = 1` first, check speed and memory, then the real run.
"""),
        code('''
DATA_REPO = "CHANGE_ME/s3-asr-f1-data"
CKPT_REPO = "CHANGE_ME/s3-asr-f1-ckpt"   # private Hub model repo, created automatically
STEPS = 8000
LR = 1e-4
WARMUP = 500
BATCH_SEC = 200        # seconds of audio per batch; lower it if the GPU runs out of memory
WORKERS = 3
MAX_HOURS = 11.3       # stop cleanly before the ~12 h session limit
VAL_SHARD = "vox-00000"  # held out from training, used for validation
'''),
        code("!pip -q install sentencepiece soxr soundfile huggingface_hub jiwer"),
        SECRETS,
        code('''
import os, subprocess
OIDO = f"{WORK}/oido"
if not os.path.exists(OIDO):
    subprocess.run(["git", "clone", "--depth", "1", "https://github.com/lokutor-ai/oido.git", OIDO], check=True)
os.environ["OIDO_DIR"] = OIDO
'''),
        embed("dequant_tnm.py"),
        embed("hub_sync.py"),
        code('''
INIT = f"{WORK}/oido_es_fp"
if not os.path.exists(f"{INIT}/init.pt"):
    !python dequant_tnm.py {OIDO}/models/oido_es.tnm {OIDO}/models/oido_es/tokenizer.model {INIT} --verify
'''),
        code('''
import glob, json, tarfile
from huggingface_hub import snapshot_download
DATA = f"{WORK}/data"
snapshot_download(DATA_REPO, repo_type="dataset", local_dir=DATA, token=os.environ["HF_TOKEN"])
train, val = [], []
for man in sorted(glob.glob(f"{DATA}/shards/*.jsonl")):
    tar = man[:-6] + ".tar"
    if not os.path.exists(man[:-6]):
        with tarfile.open(tar) as tf:
            tf.extractall(DATA)
    rows = [json.loads(l) for l in open(man, encoding="utf-8")]
    for r in rows:
        r["wav"] = f"{DATA}/{r['wav']}"
    (val if VAL_SHARD in man else train).extend(rows)
for name, rows in (("train", train), ("val", val)):
    with open(f"{WORK}/{name}.jsonl", "w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\\n")
print(len(train), "train utts,", sum(r["duration"] for r in train) / 3600, "h;", len(val), "val utts")
'''),
        code("!nvidia-smi"),
        code('''
!python hub_sync.py --repo {CKPT_REPO} --out {WORK}/exp --max_hours {MAX_HOURS} -- \\
    python {OIDO}/train/train_nemo_stream.py --train {WORK}/train.jsonl --val {WORK}/val.jsonl \\
    --nemo {INIT} --init {INIT}/init.pt --stream --lang es --out {WORK}/exp \\
    --steps {STEPS} --lr {LR} --warmup {WARMUP} --batch_sec {BATCH_SEC} --workers {WORKERS} --bits 0
'''),
        code('''
# Export the EMA weights to the engine format and push the .tnm next to the checkpoints.
import sys
sys.path.insert(0, f"{OIDO}/train")
from export_nemo import export
from huggingface_hub import HfApi
if os.path.exists(f"{WORK}/exp/last.pt"):
    export(INIT, f"{WORK}/exp/oido_es_tel.tnm", 8, f"{WORK}/exp/last.pt", f"{INIT}/tokenizer.model")
    HfApi(token=os.environ["HF_TOKEN"]).upload_file(path_or_fileobj=f"{WORK}/exp/oido_es_tel.tnm",
        path_in_repo="oido_es_tel.tnm", repo_id=CKPT_REPO)
'''),
    ])


def main():
    for name, nb in (("nb_build_data.ipynb", build_data_nb()), ("nb_train.ipynb", build_train_nb())):
        (F1 / name).write_text(json.dumps(nb, indent=1, ensure_ascii=False), encoding="utf-8")
        print("wrote", F1 / name)


if __name__ == "__main__":
    main()
