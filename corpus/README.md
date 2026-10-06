# Corpus

Two sources, one vocabulary-tier scheme.

| Source | Files | Size |
|--------|-------|------|
| `semantic_fraud` text, synthesized offline with Windows OneCore TTS (es-MX Raul, Sabina) | `text/utterances.jsonl`, `text/vocabulary.tsv`, audio in `data/tts/` | 814 utterances, 1121 words |
| Two-person reading scripts (human recordings) | `scripts/dialogues_v*.md` -> `text/dialogues.jsonl` | v1: 50 dialogues, +780 new words |

```bash
python corpus/build_text_corpus.py           # text tiers from semantic_fraud
python corpus/synthesize.py                  # TTS words (3 prosody variants) + sentences
python corpus/parse_dialogues.py corpus/scripts/dialogues_v1.md
```

## Caveats for the paper

- `semantic_fraud` is synthetic, single-author text (`fraud_truth=null`); it is not real-call data.
- TTS has two voices only; isolated-word clips are padded with silence by the engine.
- Human recordings of the scripts are the path to vocabularies above ~1900 words and to
  speaker variability that TTS cannot provide.

## Recording protocol (two readers)

1. Format: WAV, 16 kHz, mono, 16-bit. Quiet room, phone held at normal distance
   (or the same USB mic for every session).
2. One file per turn: `rec/<reader>/<dialogue_id>_<turn:02d>_<A|B>.wav`, so turns can be
   aligned with `text/dialogues.jsonl` without forced alignment.
3. Each reader records both roles across sessions (swap A/B on a second pass).
4. Read naturally; do not correct small slips, but re-record if a word is skipped.
5. Note in `rec/<reader>/session.txt`: date, device, room, any deviations.
