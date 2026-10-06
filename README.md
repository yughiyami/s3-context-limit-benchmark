# s3-context-limit-benchmark

On-device benchmark for an ESP32-S3: how far can a microcontroller keep detecting
fraud context in phone-call speech as the vocabulary grows, and which combination of
feature extraction and ASR degrades last.

- `firmware/` — ESP-IDF 5.4 app for ESP32-S3 (16 MB flash, 8 MB octal PSRAM).
- `host/` — Python client that streams audio over serial, collects metrics and checks
  on-device features against a NumPy reference.
- `docs/experiment-flow.md` — experiment design, phases and metrics.
- `scripts/idf.sh` — runs `idf.py` from Git Bash on Windows.

## Quick start

```bash
bash scripts/idf.sh build
bash scripts/idf.sh -p COM9 -b 921600 flash
pip install -r host/requirements.txt
cd host && python -m s3bench selftest
```

Corpus audio and raw run logs are not committed (see `.gitignore`).
