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

## Host links

The firmware listens on both ports and answers on the one that sent the request:

| Port | USB ID | Notes |
|------|--------|-------|
| UART (CH343 bridge) | `1A86:55D3` | 921600 baud, ~1 s per second of audio |
| Native USB-Serial-JTAG | `303A:1001` | ~3.6x faster; occasionally drops a 64-byte packet in long bursts (evaluator retries the window) |

After flashing over the native port the chip can stay in download mode (the RTS reset does
not always leave the ROM bootloader). Kick it into the app with:

```bash
esptool --chip esp32s3 --port COM8 --before no-reset --after watchdog-reset chip-id
```
