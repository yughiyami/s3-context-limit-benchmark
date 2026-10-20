"""Phase F2: distil the 16-layer streaming Conformer-CTC (teacher) into a shallower student for the ESP32-S3.

The student starts from an evenly spaced subset of the teacher's layers (f2/shrink_export.drop_layers), so it
begins close to the teacher and only has to re-learn how the remaining layers fit together. Each batch:
  - chunk size and left context are drawn as in Oído's streaming trainer (or full context with --p_full);
  - the frozen teacher runs on the same features in the SAME mode (matched-mode distillation: a chunked student
    learns from chunked teacher posteriors, which is what it will have to imitate on the device);
  - loss = CTC(student) + --kd * frame-level KL(teacher || student), temperature --temp.
Reuses Oído's training code (feature front end, streaming model, data loading) from OIDO_DIR/train.

Resumable like the F1 run: <out>/ckpt.pt is saved atomically every --save_every steps (wrap with f1/hub_sync.py),
and <out>/last.pt holds the student's EMA weights for f2/shrink_export.py --student.

  python f2/train_student.py --teacher exp/f1/last.pt --nemo models/f1/oido_es_fp --layers 8 \
      --train train.jsonl --val val.jsonl --out exp/f2_L8
"""

import argparse
import copy
import math
import os
import random
import sys
import time
from pathlib import Path

import sentencepiece as spm
import torch
import torch.nn.functional as F
from torch.utils.data import DataLoader

ROOT = Path(__file__).resolve().parents[1]
OIDO = Path(os.environ.get("OIDO_DIR", ROOT.parent / "third_party" / "oido"))
sys.path.insert(0, str(OIDO / "train"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from data import BucketBatchSampler, collate, load_manifest  # noqa: E402
from nemo_small import NemoSmall  # noqa: E402
from train_nemo_stream import AugDataset, BatchPre, SModel, ctc_greedy  # noqa: E402
from shrink_export import drop_layers  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--teacher", required=True, help="checkpoint with 'model' (+ norm_mean/norm_std): F1 last.pt or init.pt")
    ap.add_argument("--nemo", required=True, help="dir with state_dict_plain.pt and tokenizer.model")
    ap.add_argument("--layers", type=int, required=True)
    ap.add_argument("--train", required=True)
    ap.add_argument("--val", default="")
    ap.add_argument("--lang", default="es")
    ap.add_argument("--out", required=True)
    ap.add_argument("--steps", type=int, default=12000)
    ap.add_argument("--lr", type=float, default=5e-4)
    ap.add_argument("--warmup", type=int, default=500)
    ap.add_argument("--batch_sec", type=float, default=200)
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--kd", type=float, default=1.0)
    ap.add_argument("--temp", type=float, default=1.0)
    ap.add_argument("--chunks", default="8,16,24,32")
    ap.add_argument("--lefts", default="64,128,256")
    ap.add_argument("--p_full", type=float, default=0.2)
    ap.add_argument("--val_chunk", type=int, default=32)
    ap.add_argument("--val_left", type=int, default=128)
    ap.add_argument("--val_every", type=int, default=1000)
    ap.add_argument("--save_every", type=int, default=500)
    ap.add_argument("--max_dur", type=float, default=20.0)
    a = ap.parse_args()

    dev = "cuda"
    os.makedirs(a.out, exist_ok=True)
    torch.manual_seed(0)
    random.seed(0)
    sd = torch.load(f"{a.nemo}/state_dict_plain.pt", map_location="cpu")
    tck = torch.load(a.teacher, map_location="cpu")
    mean, std = tck["norm_mean"], tck["norm_std"]
    tbase = NemoSmall(sd)
    tbase.load_state_dict(tck["model"])
    teacher = SModel(tbase).to(dev).eval()
    for p in teacher.parameters():
        p.requires_grad_(False)
    model = SModel(drop_layers(copy.deepcopy(tbase), a.layers)).to(dev)
    for p in model.parameters():  # the copy inherits the frozen teacher's flags
        p.requires_grad_(True)
    n_s = sum(p.numel() for p in model.parameters())
    print(f"student {len(model.m.layers)} layers, {n_s / 1e6:.2f} M parameters", flush=True)

    sp = spm.SentencePieceProcessor(model_file=f"{a.nemo}/tokenizer.model")
    V = sp.get_piece_size()
    items = load_manifest(a.train.split(","), max_dur=a.max_dur, lang=a.lang)
    for it in items:
        it["ids"] = sp.encode(it["text"])
    items = [it for it in items if 0 < len(it["ids"]) < it["dur"] * 25 * 0.8]
    print(f"train utts {len(items)} ({sum(it['dur'] for it in items) / 3600:.0f} h)", flush=True)
    val = []
    for v in [x for x in a.val.split(",") if x]:
        vv = load_manifest([v], max_dur=35.0, lang=a.lang)
        val += vv[:: max(1, len(vv) // 150)][:150]
    pre = BatchPre(sd["preprocessor.featurizer.window"], sd["preprocessor.featurizer.fb"], mean, std).to(dev)

    ema = copy.deepcopy(model).eval()
    for p in ema.parameters():
        p.requires_grad_(False)
    opt = torch.optim.AdamW(model.parameters(), lr=a.lr, betas=(0.9, 0.98), weight_decay=1e-3)
    step = 0
    ckpt_path = f"{a.out}/ckpt.pt"
    if os.path.exists(ckpt_path):
        ck = torch.load(ckpt_path, map_location="cpu")
        assert ck["layers"] == a.layers, "checkpoint has a different student depth"
        model.m.load_state_dict(ck["model"]); ema.m.load_state_dict(ck["ema"]); opt.load_state_dict(ck["opt"])
        step = ck["step"]
        print("resumed at step", step, flush=True)
    chunks = [int(c) for c in a.chunks.split(",")]
    lefts = [int(c) for c in a.lefts.split(",")]

    def save():
        st = {"model": model.m.state_dict(), "ema": ema.m.state_dict(), "opt": opt.state_dict(), "step": step,
              "layers": a.layers, "norm_mean": mean, "norm_std": std, "stream": True}
        torch.save(st, ckpt_path + ".tmp"); os.replace(ckpt_path + ".tmp", ckpt_path)
        torch.save({"model": ema.m.state_dict(), "layers": a.layers, "step": step, "norm_mean": mean,
                    "norm_std": std, "stream": True}, f"{a.out}/last.pt.tmp")
        os.replace(f"{a.out}/last.pt.tmp", f"{a.out}/last.pt")

    def evaluate(net, chunk, left):
        import jiwer
        import soundfile as sf
        net.eval()
        hyps, refs = [], []
        with torch.no_grad():
            for it in val:
                w, _ = sf.read(it["wav"], dtype="float32")
                f, fl = pre(torch.from_numpy(w)[None].to(dev), torch.tensor([len(w)], device=dev))
                lg, ol = net(f, fl, chunk, left)
                hyps.append(sp.decode(ctc_greedy(lg[0], int(ol[0]), V))); refs.append(it["text"])
        return 100 * jiwer.wer(refs, hyps)

    def report(tag, net):
        if val:
            print(f"step {step} {tag} val WER chunk{a.val_chunk}/left{a.val_left} "
                  f"{evaluate(net, a.val_chunk, a.val_left):.2f}", flush=True)

    if step == 0:
        report("teacher", teacher)
        report("student init", model)
        model.train()
    sampler = BucketBatchSampler(items, a.batch_sec, seed=1)
    ep, t0, ag = step // max(1, len(sampler)), time.time(), 0.0
    while step < a.steps:
        sampler.set_epoch(ep)
        dl = DataLoader(AugDataset(items, None), batch_sampler=sampler, collate_fn=collate, num_workers=a.workers,
                        pin_memory=True, prefetch_factor=4 if a.workers else None)
        for wav, lens, tokb, tl, _ in dl:
            wav = wav.to(dev).float() / 32768.0
            lens, tokb, tl = lens.to(dev), tokb.to(dev), tl.to(dev)
            with torch.no_grad():
                wav = wav * (10.0 ** (torch.empty(wav.shape[0], 1, device=dev).uniform_(-12, 12) / 20.0))
                f, fl = pre(wav, lens)
            chunk = 0 if random.random() < a.p_full else random.choice(chunks)
            left = random.choice(lefts) if chunk else 0
            with torch.no_grad(), torch.autocast("cuda", dtype=torch.bfloat16):
                tg, _ = teacher(f, fl, chunk, left)
            with torch.autocast("cuda", dtype=torch.bfloat16):
                lg, ol = model(f, fl, chunk, left)
            lp = lg.float().log_softmax(-1)
            loss = F.ctc_loss(lp.transpose(0, 1), tokb, ol, tl, blank=V, reduction="sum", zero_infinity=True) / tl.sum()
            if a.kd:
                tp = (tg.float() / a.temp).log_softmax(-1)
                sp_t = (lg.float() / a.temp).log_softmax(-1)
                valid = (torch.arange(lp.shape[1], device=dev)[None] < ol[:, None]).float()
                kl = (tp.exp() * (tp - sp_t)).sum(-1)
                loss = loss + a.kd * a.temp ** 2 * (kl * valid).sum() / valid.sum()
            lr = a.lr * min(1.0, (step + 1) / a.warmup) * (0.05 + 0.95 * 0.5 * (1 + math.cos(math.pi * min(1.0, step / a.steps))))
            for g in opt.param_groups:
                g["lr"] = lr
            opt.zero_grad(set_to_none=True)
            loss.backward()
            torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
            opt.step()
            with torch.no_grad():
                dec = min(0.999, (1 + step) / (10 + step))
                for pe_, pm in zip(ema.parameters(), model.parameters()):
                    pe_.mul_(dec).add_(pm.detach(), alpha=1 - dec)
            step += 1
            ag += loss.item()
            if step % 100 == 0:
                print(f"step {step} loss {ag / 100:.4f} lr {lr:.2e} {time.time() - t0:.0f}s", flush=True)
                ag = 0.0
            if step % a.save_every == 0:
                save()
            if step % a.val_every == 0:
                report("EMA", ema)
            if step >= a.steps:
                break
        ep += 1
    save()
    report("final EMA", ema)


if __name__ == "__main__":
    main()
