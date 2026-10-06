# Experiment flow

Goal: measure how far an ESP32-S3 (8 MB PSRAM) can keep detecting fraud context as the
spoken vocabulary grows beyond the current ~300-word working limit, and compare
feature-extraction / ASR combinations running entirely on the same chip.

## Setup

```
PC (host/)                                   ESP32-S3 (firmware/), COM9 via CH343
-------------------------------------------  -----------------------------------------
corpus WAV (16 kHz mono int16)  --BEGIN-->   allocate PCM buffer in PSRAM
                                 --PCM x N->  ACK per chunk (flow control)
                                 --END---->   features(feature_id) -> asr(asr_id)
metrics, WER, fraud F1          <--@RESULT--  timings, heap, PSRAM, text
reference check (NumPy)         <--@F rows--  optional feature dump
```

Audio comes from the PC so every combination sees byte-identical input.
Compute time is measured on-device (`esp_timer`) and excludes UART transfer.

## Phases

| Phase | Deliverable | Status |
|-------|-------------|--------|
| F0 | Host <-> S3 protocol, PSRAM buffering, metrics | done |
| F1 | Front-ends validated against NumPy: logmel40, mfcc13 | done |
| F1b | Front-ends: Whisper log-mel 80, PCEN, raw-waveform (SincNet-style) | todo |
| F2 | Fraud corpus with nested vocabularies: 50, 100, 300, 500, 1000, 2000+ words | todo |
| F3 | ASR back-ends on-device (see candidates) | todo |
| F4 | Full matrix run: front-end x ASR x vocabulary size x noise/SNR | todo |
| F5 | Degradation curves: where fraud-context detection collapses, and why | todo |

## Matrix dimensions

- **Front-end**: logmel40, mfcc13, whisper-mel80, PCEN, raw waveform.
- **ASR back-end** (candidates, to be verified for Spanish support and memory fit):
  - Espressif ESP-SR MultiNet (command-list recognizer; check language and command-count limits).
  - Word-level CNN classifier (DS-CNN / ResNet-style) via ESP-DL or TFLite Micro, one model per vocabulary size.
  - Small CTC model (characters or phonemes) + lexicon decoding.
- **Vocabulary size**: nested sets, so a larger set always contains the smaller one.
- **Conditions**: clean, phone-band (300-3400 Hz), additive noise at several SNRs.

## Metrics per run

- On-device: `t_feat_us`, `t_asr_us`, RTF, internal heap minimum, PSRAM free, model size in flash.
- Recognition: word accuracy / WER on the target vocabulary, keyword F1.
- Context: fraud-call detection F1 using the recognized words, versus vocabulary size.

The paper's central plot: fraud-context F1 (y) vs vocabulary size (x), one curve per
front-end x ASR combination, annotated with RTF and memory at each point.

## Reproducing

```bash
bash scripts/idf.sh build
bash scripts/idf.sh -p COM9 -b 921600 flash
cd host && python -m s3bench ping
cd host && python -m s3bench selftest
cd host && python -m s3bench run path/to/audio.wav --feature mfcc13
```
