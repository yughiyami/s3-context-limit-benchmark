"""Phase F1: run a training command so that a disconnect never loses more than --every seconds of work.

1. Before starting, download <out>/ckpt.pt from the private Hub model repo if it exists (the trainer resumes from it).
2. While the command runs, upload ckpt.pt (and the exported best/last model files) whenever they change, at most
   every --every seconds.
3. On exit (normal end, error, SIGTERM when Kaggle/Colab stops the session, or --max_hours reached) do a final
   upload. The trainer saves ckpt.pt every --save_every steps, so a stop loses at most that much work.

The same command works on Kaggle (commit/background run) and Colab, so a run can start on one and continue on the
other. The token is read from the environment (HF_TOKEN); on Kaggle/Colab load it from the platform secrets first.

  python f1/hub_sync.py --repo <user>/s3-asr-f1-ckpt --out exp/f1 -- \
      python third_party/oido/train/train_nemo_stream.py --out exp/f1 ...
"""

import argparse
import os
import signal
import subprocess
import sys
import threading
import time
from pathlib import Path

SYNC_FILES = ("ckpt.pt", "best.pt", "last.pt", "log.txt", "train_log.jsonl")


def api():
    from huggingface_hub import HfApi

    return HfApi(token=os.environ.get("HF_TOKEN"))


def pull(repo: str, out: Path) -> None:
    from huggingface_hub import hf_hub_download
    from huggingface_hub.utils import EntryNotFoundError, RepositoryNotFoundError

    out.mkdir(parents=True, exist_ok=True)
    if (out / "ckpt.pt").exists():
        print("[hub_sync] local ckpt.pt present, not pulling", flush=True)
        return
    try:
        hf_hub_download(repo, "ckpt.pt", local_dir=str(out), token=os.environ.get("HF_TOKEN"))
        print("[hub_sync] resumed from hub checkpoint", flush=True)
    except (EntryNotFoundError, RepositoryNotFoundError):
        print("[hub_sync] no checkpoint on the hub yet: fresh start", flush=True)


class Pusher:
    def __init__(self, repo: str, out: Path, every: float):
        self.repo, self.out, self.every = repo, out, every
        self.sent: dict[str, float] = {}
        self.lock = threading.Lock()
        api().create_repo(repo, private=True, exist_ok=True)

    def push(self, reason: str) -> None:
        with self.lock:
            for name in SYNC_FILES:
                p = self.out / name
                if not p.exists() or self.sent.get(name) == p.stat().st_mtime:
                    continue
                mtime = p.stat().st_mtime
                tmp = p.with_suffix(p.suffix + ".upload")  # snapshot: the trainer may rewrite the file meanwhile
                tmp.write_bytes(p.read_bytes())
                api().upload_file(path_or_fileobj=str(tmp), path_in_repo=name, repo_id=self.repo,
                                  commit_message=f"{reason}: {name}")
                tmp.unlink()
                self.sent[name] = mtime
                print(f"[hub_sync] uploaded {name} ({reason})", flush=True)

    def loop(self, stop: threading.Event) -> None:
        while not stop.wait(self.every):
            try:
                self.push("periodic")
            except Exception as e:  # a failed upload must never kill training
                print(f"[hub_sync] upload failed, will retry: {e!r}", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True, help="private Hub model repo for checkpoints")
    ap.add_argument("--out", required=True, help="trainer output directory (holds ckpt.pt)")
    ap.add_argument("--every", type=float, default=1800.0)
    ap.add_argument("--max_hours", type=float, default=0.0,
                    help="stop the trainer cleanly after this long (Kaggle sessions end at ~12 h: use 11.3)")
    ap.add_argument("cmd", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    cmd = a.cmd[1:] if a.cmd and a.cmd[0] == "--" else a.cmd
    assert cmd, "give the training command after --"
    out = Path(a.out)

    pull(a.repo, out)
    pusher = Pusher(a.repo, out, a.every)
    stop = threading.Event()
    thread = threading.Thread(target=pusher.loop, args=(stop,), daemon=True)
    thread.start()
    proc = subprocess.Popen(cmd)

    def on_term(signum, _frame):  # platform is shutting the session down: let the trainer stop, then save
        print(f"[hub_sync] signal {signum}: stopping trainer and uploading", flush=True)
        proc.terminate()

    signal.signal(signal.SIGTERM, on_term)
    if a.max_hours > 0:  # leave time for the final upload before the platform kills the session
        timer = threading.Timer(a.max_hours * 3600, lambda: on_term("max_hours", None))
        timer.daemon = True
        timer.start()
    code = proc.wait()
    stop.set()
    thread.join(timeout=5)
    pusher.push("final")
    print(f"[hub_sync] trainer exited with code {code} at {time.strftime('%H:%M:%S')}", flush=True)
    sys.exit(code)


if __name__ == "__main__":
    main()
