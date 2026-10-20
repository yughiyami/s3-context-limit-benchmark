"""Generates the self-contained Kaggle/Colab notebook of Phase F2 (distillation into a shallower student).

Same scheme as the F1 notebooks (f1/make_notebooks.py): our scripts are embedded as %%writefile cells, Oído is
cloned, data shards come from the F1 dataset repo and checkpoints go to a private Hub repo through hub_sync.

  python f2/make_notebook.py      # writes f2/nb_distill.ipynb
"""

import json
import sys
from pathlib import Path

F2 = Path(__file__).resolve().parent
sys.path.insert(0, str(F2.parent / "f1"))
import make_notebooks as f1nb  # noqa: E402

# the F1 cell that downloads the shards and writes train.jsonl / val.jsonl
DATA_CELL = next(c for c in f1nb.build_train_nb()["cells"] if "snapshot_download" in "".join(c["source"]))


def embed(path: Path):
    return f1nb.code(f"%%writefile {path.name}\n" + path.read_text(encoding="utf-8"))


def build():
    return f1nb.notebook([
        f1nb.md("""
# Phase F2: distil the streaming Conformer-CTC into a shallower student

GPU session, resumable (checkpoints in `STUDENT_REPO`, pushed every 30 minutes). On Kaggle:
**Save Version -> Save & Run All (Commit)**. The teacher is the F1 telephone model (`last.pt` in `TEACHER_REPO`);
if that does not exist yet, Oído's original Spanish model is used.
`LAYERS` comes from the on-board sweep (results/f2): the deepest student that still runs in real time.
"""),
        f1nb.code('''
DATA_REPO = "CHANGE_ME/s3-asr-f1-data"
TEACHER_REPO = "CHANGE_ME/s3-asr-f1-ckpt"
LAYERS = 8
STUDENT_REPO = f"CHANGE_ME/s3-asr-f2-L{LAYERS}"   # private Hub model repo, created automatically
STEPS = 12000
LR = 5e-4
KD = 1.0
BATCH_SEC = 200
WORKERS = 3
MAX_HOURS = 11.3
VAL_SHARD = "vox-00000"
'''),
        f1nb.code("!pip -q install sentencepiece soxr soundfile huggingface_hub jiwer"),
        f1nb.SECRETS,
        f1nb.code('''
import os, subprocess
OIDO = f"{WORK}/oido"
if not os.path.exists(OIDO):
    subprocess.run(["git", "clone", "--depth", "1", "https://github.com/lokutor-ai/oido.git", OIDO], check=True)
os.environ["OIDO_DIR"] = OIDO
'''),
        embed(F2.parent / "f1" / "dequant_tnm.py"),
        embed(F2.parent / "f1" / "hub_sync.py"),
        embed(F2 / "shrink_export.py"),
        embed(F2 / "train_student.py"),
        f1nb.code('''
INIT = f"{WORK}/oido_es_fp"
if not os.path.exists(f"{INIT}/init.pt"):
    !python dequant_tnm.py {OIDO}/models/oido_es.tnm {OIDO}/models/oido_es/tokenizer.model {INIT} --verify
from huggingface_hub import hf_hub_download
try:
    TEACHER = hf_hub_download(TEACHER_REPO, "last.pt", local_dir=f"{WORK}/teacher", token=os.environ["HF_TOKEN"])
except Exception as e:
    print("no F1 teacher yet, using the original Spanish model:", type(e).__name__)
    TEACHER = f"{INIT}/init.pt"
print("teacher:", TEACHER)
'''),
        DATA_CELL,
        f1nb.code("!nvidia-smi"),
        f1nb.code('''
!python hub_sync.py --repo {STUDENT_REPO} --out {WORK}/exp_f2 --max_hours {MAX_HOURS} -- \\
    python train_student.py --teacher {TEACHER} --nemo {INIT} --layers {LAYERS} \\
    --train {WORK}/train.jsonl --val {WORK}/val.jsonl --out {WORK}/exp_f2 \\
    --steps {STEPS} --lr {LR} --kd {KD} --batch_sec {BATCH_SEC} --workers {WORKERS}
'''),
        f1nb.code('''
# Export the student's EMA weights to the engine format and push the .tnm next to the checkpoints.
from huggingface_hub import HfApi
if os.path.exists(f"{WORK}/exp_f2/last.pt"):
    tnm = f"{WORK}/exp_f2/oido_es_L{LAYERS}.tnm"
    !python shrink_export.py --fp_dir {INIT} --student {WORK}/exp_f2/last.pt --out {tnm}
    HfApi(token=os.environ["HF_TOKEN"]).upload_file(path_or_fileobj=tnm, path_in_repo=os.path.basename(tnm),
        repo_id=STUDENT_REPO)
'''),
    ])


def main():
    out = F2 / "nb_distill.ipynb"
    out.write_text(json.dumps(build(), indent=1, ensure_ascii=False), encoding="utf-8")
    print("wrote", out)


if __name__ == "__main__":
    main()
