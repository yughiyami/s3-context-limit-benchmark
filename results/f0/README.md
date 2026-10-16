# Phase F0: baseline reproduction (Oído Spanish, Conformer-CTC Small int8)

Date: 2026-10-16. Model: `oido_es.tnm` (14.0 MB, int8) + `oido_es.tlm` (1.3 MB GRU language model), from
`github.com/lokutor-ai/oido` (code GPLv3, model CC-BY-4.0), cloned outside this repo in `../third_party/oido`.

## Word error rate, host build of the same C engine (WSL Debian, gcc 14)

Subsets selected like Oído's `eval_external.py` (`items[::len//400][:400]`), Spanish normalizer from Oído
(`train/data.py`), references with digits dropped (FLEURS 400 -> 333).

| Subset | Published greedy | Measured greedy | Published + LM (beam 4) | Measured + LM |
|---|---|---|---|---|
| MLS es test, 400 utterances (1.68 h) | 14.21 | **14.13** | 10.63 | **10.61** |
| FLEURS es_419 test, 333 utterances (1.11 h) | 16.92 | **16.92** | 11.31 | **11.33** |

Gate (within +/-2 points of the published numbers): **passed**, all within 0.1 points.
Files: `host_greedy.txt`, `host_lm.txt`, per-utterance dumps `host_*.test_*.jsonl.txt`.

## On the ESP32-S3 (our board: QFN56 rev 0.2, 16 MB flash, 8 MB octal PSRAM; one core, 240 MHz)

Oído file-mode firmware (ESP-IDF 5.5.1, layout `nemo16lm`, language model on), 12 digit-free FLEURS clips of
5.9-10.6 s (107.2 s of audio), flashed and read over UART with `f0/board_f0.py`.

| Metric | Published | Measured |
|---|---|---|
| Real-time factor (compute / audio), Spanish | 2.06 (12 FLEURS clips) | **2.061** (range 2.00-2.14) |
| Word error rate on the board clips | 9.3% (205 words, their clips) | 11.5% (235 words, our clips) |
| Minimum free memory during the run | README: >= 1.4 MB PSRAM free on English clips | **228 KB PSRAM, 74 KB internal** |

Files: `board_es.json`, `board_es.json.log` (raw console).

## Observations

- Real-time factor reproduces to the second decimal: the 13M-parameter model is ~2x too slow for real time
  on one core. Phase F2 (smaller encoder) is required for H1.
- Board WER differs from the host value because the 12 clips differ from the authors' and 235 words is a
  small sample (one word = 0.4 points); the host numbers above are the reliable WER.
- Free PSRAM is much lower than the README suggests. To recheck before planning on-chip fraud detection
  (Phase F6): which cache sizes the Spanish/LM build reserves.
- The firmware's LM weight comes from its sdkconfig (`CONFIG_TASR_LM_WEIGHT_X100=30`, token bonus 50), as in
  Oído's own `flash.sh`; the host run used the weights stored in the LM file.
- Board state after F0: the ESP32-S3 runs Oído's firmware. Our benchmark firmware is restored with
  `bash scripts/idf.sh -p COM9 -b 921600 flash` (plus re-flashing a model package, see HANDOFF).

## Reproduce

```bash
# Spanish test data (WSL, ~/oido-venv)
python f0/prep_es_test.py --root /mnt/d/proyectos/proyecto/s3-context-limit-benchmark/data/f0
bash f0/host_wer.sh
# board (Windows; build Oído firmware first with ESP-IDF 5.5.1, see HANDOFF)
.venv/Scripts/python f0/board_f0.py --port COM9 --clips data/f0/board_clips.json --out results/f0/board_es.json
```
