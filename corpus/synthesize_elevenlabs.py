"""Level B: multi-voice synthesis of the reading scripts with ElevenLabs catalogue voices.

Protocol rules (docs/protocolo-investigacion.md, level B): catalogue voices only (no cloning of real people),
disjoint voice sets for training and test, balanced by accent and gender, every voice recorded in a manifest so the
synthesis is reproducible, results always labelled as a synthetic condition.

Steps (the API key is read from the environment variable ELEVENLABS_API_KEY, never from a file or the command line):
  1. python corpus/synthesize_elevenlabs.py voices      # Spanish catalogue voices -> corpus/text/elevenlabs_catalog.json
  2. python corpus/synthesize_elevenlabs.py select      # balanced 14 train + 6 test -> corpus/text/voices_level_b.json
     (review the file by hand; edit it if a voice sounds wrong, keep the train/test sets disjoint)
  3. python corpus/synthesize_elevenlabs.py synth --split test --dry_run   # characters to be billed, no requests
  4. python corpus/synthesize_elevenlabs.py synth --split test             # data/tts_b/<split>/<rendition>/...
Voices are paired (A = caller, B = receiver); each pair reads every dialogue twice with the roles swapped, so 6 test
voices give 6 renditions x 49 test dialogues = 294 calls. Existing WAVs are kept, so a run can be resumed.
"""

import argparse
import datetime
import json
import os
import random
import time
import urllib.error
import urllib.parse
import urllib.request
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
API = "https://api.elevenlabs.io"
CATALOG = ROOT / "text" / "elevenlabs_catalog.json"
VOICES = ROOT / "text" / "voices_level_b.json"
OUT = REPO / "data" / "tts_b"
MODEL = "eleven_multilingual_v2"
SETTINGS = {"stability": 0.5, "similarity_boost": 0.75, "style": 0.0, "use_speaker_boost": True}
SR = 16000


def request(method: str, path: str, body: dict | None = None, query: dict | None = None, tries: int = 6) -> bytes:
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        raise SystemExit("set ELEVENLABS_API_KEY in the environment first")
    url = API + path + ("?" + urllib.parse.urlencode(query) if query else "")
    data = json.dumps(body).encode() if body is not None else None
    for attempt in range(tries):
        req = urllib.request.Request(url, data=data, method=method,
                                     headers={"xi-api-key": key, "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and attempt < tries - 1:
                time.sleep(2 ** attempt * 2)
                continue
            raise SystemExit(f"{method} {path}: HTTP {e.code} {e.read()[:300]!r}")
        except urllib.error.URLError:
            if attempt == tries - 1:
                raise
            time.sleep(2 ** attempt * 2)
    raise RuntimeError("unreachable")


def cmd_voices(_a):
    """Spanish voices of the public library (catalogue), with accent, gender and age."""
    voices, page = [], 0
    while True:
        r = json.loads(request("GET", "/v1/shared-voices", query={"language": "es", "page_size": 100, "page": page}))
        voices += [{k: v.get(k) for k in ("voice_id", "public_owner_id", "name", "gender", "age", "accent",
                                          "category", "use_case", "descriptive", "cloned_by_count")}
                   for v in r.get("voices", [])]
        if not r.get("has_more") or page >= 20:
            break
        page += 1
    CATALOG.write_text(json.dumps(voices, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(voices)} Spanish catalogue voices -> {CATALOG}")


def cmd_select(a):
    """Pick n_train + n_test voices balanced by accent and gender (most used first), disjoint sets."""
    cat = [v for v in json.loads(CATALOG.read_text(encoding="utf-8")) if v.get("gender") in ("male", "female")]
    cat.sort(key=lambda v: -(v.get("cloned_by_count") or 0))
    groups: dict[tuple, list] = {}
    for v in cat:
        groups.setdefault((v.get("accent") or "?", v["gender"]), []).append(v)
    picked, keys = [], sorted(groups, key=lambda k: -len(groups[k]))
    while len(picked) < a.n_train + a.n_test and any(groups[k] for k in keys):
        for k in keys:  # round robin over accent x gender
            if groups[k] and len(picked) < a.n_train + a.n_test:
                picked.append(groups[k].pop(0))
    rng = random.Random(0)
    rng.shuffle(picked)
    # test: alternate genders so every test pair is mixed when possible
    fem = [v for v in picked if v["gender"] == "female"]
    mal = [v for v in picked if v["gender"] == "male"]
    test = []
    while len(test) < a.n_test and (fem or mal):
        src = fem if (len(test) % 2 == 0 and fem) or not mal else mal
        test.append(src.pop(0))
    train = [v for v in picked if v not in test]
    out = {"provider": "elevenlabs", "model": MODEL, "settings": SETTINGS,
           "selected": datetime.date.today().isoformat(), "train": train, "test": test}
    VOICES.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for split in ("train", "test"):
        print(split, [(v["name"], v.get("accent"), v["gender"]) for v in out[split]])


def renditions(voices: list) -> list[dict]:
    """Consecutive voices form pairs; each pair reads with A/B swapped."""
    out = []
    for i in range(0, len(voices) - 1, 2):
        v1, v2 = voices[i], voices[i + 1]
        out += [{"A": v1, "B": v2}, {"A": v2, "B": v1}]
    return out


def write_wav(path: Path, pcm: bytes):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    with wave.open(str(tmp), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm)
    os.replace(tmp, path)


def cmd_synth(a):
    sel = json.loads(VOICES.read_text(encoding="utf-8"))
    split_of = json.loads((ROOT / "text" / "dialogue_split.json").read_text(encoding="utf-8"))
    dialogues = [json.loads(l) for l in (ROOT / "text" / "dialogues.jsonl").read_text(encoding="utf-8").splitlines()]
    dialogues = [d for d in dialogues if split_of[d["id"]] == a.split]
    rends = renditions(sel[a.split])
    out_dir = OUT / a.split
    jobs = []
    for r, voices in enumerate(rends):
        for d in dialogues:
            for t, turn in enumerate(d["turns"], 1):
                v = voices[turn["speaker"]]
                jobs.append({"path": out_dir / f"r{r}" / f"{d['id']}_{t:02d}_{turn['speaker']}.wav", "voice": v,
                             "text": turn["text"], "meta": {"dialogue": d["id"], "label": d["label"], "rendition": r,
                                                           "turn": t, "speaker": turn["speaker"]}})
    pending = [j for j in jobs if not j["path"].exists()]
    chars = sum(len(j["text"]) for j in pending)
    print(f"{a.split}: {len(rends)} renditions x {len(dialogues)} dialogues, {len(jobs)} turns, "
          f"{len(pending)} pending, {chars} characters to synthesize")
    if a.dry_run:
        return
    for i, j in enumerate(pending, 1):
        v = j["voice"]
        body = {"text": j["text"], "model_id": sel["model"], "voice_settings": sel["settings"], "language_code": "es",
                "seed": 1234}
        pcm = request("POST", f"/v1/text-to-speech/{v['voice_id']}", body, {"output_format": f"pcm_{SR}"})
        write_wav(j["path"], pcm)
        if i % 25 == 0:
            print(f"  {i}/{len(pending)}", flush=True)
    with open(out_dir / "manifest.jsonl", "w", encoding="utf-8", newline="\n") as f:
        for j in jobs:
            if not j["path"].exists():
                continue
            with wave.open(str(j["path"]), "rb") as w:
                seconds = w.getnframes() / w.getframerate()
            v = j["voice"]
            f.write(json.dumps({"path": j["path"].relative_to(REPO).as_posix(), "seconds": round(seconds, 3),
                                "text": j["text"], "condition": "synthetic", "provider": "elevenlabs",
                                "model": sel["model"], "voice_id": v["voice_id"], "voice_name": v["name"],
                                "accent": v.get("accent"), "gender": v["gender"], **j["meta"]},
                               ensure_ascii=False) + "\n")
    print("manifest written:", out_dir / "manifest.jsonl")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("voices")
    s = sub.add_parser("select")
    s.add_argument("--n_train", type=int, default=14)
    s.add_argument("--n_test", type=int, default=6)
    s = sub.add_parser("synth")
    s.add_argument("--split", choices=["train", "test"], default="test")
    s.add_argument("--dry_run", action="store_true")
    a = ap.parse_args()
    {"voices": cmd_voices, "select": cmd_select, "synth": cmd_synth}[a.cmd](a)


if __name__ == "__main__":
    main()
