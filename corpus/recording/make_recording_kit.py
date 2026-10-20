"""Level C recording kit: printable reading sheets for the 49 test dialogues, plus instructions.

Design: 2 pairs of speakers (P1+P2, P3+P4). Each pair reads every test dialogue twice, swapping roles
(pass 1: first person reads caller A; pass 2: second person reads caller A). For each dialogue a speaker
records ONE file with all of their own turns, in order, leaving about 2 seconds of silence between turns;
check_recordings.py later splits it at the pauses and checks the turn count.

Sheets never show whether a dialogue is fraud or not, so readers do not act differently.

  python corpus/recording/make_recording_kit.py        # writes corpus/recording/kit/
"""

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "kit"
PAIRS = {"pareja1": ("P1", "P2"), "pareja2": ("P3", "P4")}

CSS = """
body { font-family: Georgia, serif; max-width: 760px; margin: 24px auto; padding: 0 16px; color: #111; }
h1 { font-size: 22px; } h2 { font-size: 18px; margin-top: 36px; border-top: 1px solid #999; padding-top: 12px; }
.file { font-family: monospace; background: #eee; padding: 2px 6px; }
.turn { margin: 10px 0; line-height: 1.5; } .mine { font-weight: bold; }
.other { color: #777; } .n { display: inline-block; width: 2.5em; color: #555; }
@media print { h2 { page-break-before: always; } }
"""


def test_dialogues():
    split = json.loads((ROOT / "corpus" / "text" / "dialogue_split.json").read_text(encoding="utf-8"))
    rows = [json.loads(l) for l in (ROOT / "corpus" / "text" / "dialogues.jsonl").read_text(encoding="utf-8").splitlines()]
    return [d for d in rows if split[d["id"]] == "test"]


def sheet(speaker: str, role: str, partner: str, pass_no: int, dialogues) -> str:
    """Reading sheet for one speaker in one pass: their turns in bold, the partner's in grey for context."""
    parts = [f"<h1>Hoja de lectura · {speaker} · pasada {pass_no}</h1>",
             f"<p>En esta pasada leés el <b>rol {role}</b> "
             f"({'quien llama' if role == 'A' else 'quien atiende'}). Tu compañero/a {partner} lee el otro rol.</p>",
             "<p>Por cada diálogo grabá <b>un solo archivo</b> con tus turnos en negrita, en orden, "
             "con <b>2 segundos de silencio</b> entre turno y turno. Los turnos en gris son del otro rol: "
             "no los leas, solo sirven para entender la conversación.</p>"]
    for d in dialogues:
        n_mine = sum(t["speaker"] == role for t in d["turns"])
        fname = f"{speaker}_{d['id']}_pasada{pass_no}_rol{role}.wav"
        parts.append(f"<h2>Diálogo {d['id']} — {n_mine} turnos tuyos</h2>")
        parts.append(f"<p>Archivo: <span class='file'>{fname}</span></p>")
        for i, t in enumerate(d["turns"], 1):
            cls = "mine" if t["speaker"] == role else "other"
            parts.append(f"<div class='turn {cls}'><span class='n'>{i}.</span>{html.escape(t['text'])}</div>")
    return f"<!doctype html><meta charset='utf-8'><title>{speaker} pasada {pass_no}</title><style>{CSS}</style>" + "".join(parts)


def main():
    dialogues = test_dialogues()
    OUT.mkdir(parents=True, exist_ok=True)
    plan = []
    for pair, (s1, s2) in PAIRS.items():
        for pass_no, (a_reader, b_reader) in ((1, (s1, s2)), (2, (s2, s1))):
            for speaker, role, partner in ((a_reader, "A", b_reader), (b_reader, "B", a_reader)):
                path = OUT / f"{speaker}_pasada{pass_no}_rol{role}.html"
                path.write_text(sheet(speaker, role, partner, pass_no, dialogues), encoding="utf-8")
                for d in dialogues:
                    plan.append({"pair": pair, "speaker": speaker, "pass": pass_no, "role": role, "dialogue": d["id"],
                                 "file": f"{speaker}_{d['id']}_pasada{pass_no}_rol{role}.wav",
                                 "turns": sum(t["speaker"] == role for t in d["turns"])})
    (OUT / "plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(dialogues)} dialogues -> {len(list(OUT.glob('*.html')))} sheets, {len(plan)} files expected")


if __name__ == "__main__":
    main()
