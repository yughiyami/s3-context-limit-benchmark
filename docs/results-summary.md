# Results summary (corpus v2)

All numbers from `results/`. Audio is offline TTS (2 voices, es-MX); see Limitations.

## Setup

- Corpus v2: 814 sentences (`semantic_fraud`) + 200 two-person dialogues (115 fraud, 61 benign,
  24 benign_hard), two voice renditions each. Dialogue split 151 train / 49 test, stratified.
- Vocabulary tiers ranked on train text only: 100, 300, 1000, 2000, 4055 words.
  Test-dialogue token coverage: 48%, 61%, 74%, 80%, 86%.
- Word classifiers (1 s window, word centred): DS-CNN, TC-ResNet8, BC-ResNet-1; front-ends MFCC-13
  and log-mel-40 computed on the ESP32-S3 (validated vs NumPy, max error 1.8e-4).
- int8 via esp-ppq with layer-wise equalization; inference with ESP-DL on ESP32-S3 (240 MHz, 8 MB PSRAM).
- Fraud context: online bag-of-words logistic detector over the recognized words, decision after
  every turn; positive prefixes from risk_turn on. 95% CIs by bootstrap over dialogues.

## Word recognition on the ESP32-S3 (int8, 300 test windows; `results/device_kws_v2.md`)

| Model | 100 | 300 | 1000 | 2000 | 4055 | Inference | RAM |
|---|---|---|---|---|---|---|---|
| TC-ResNet8 + MFCC-13 | 98.3 | 94.7 | 90.7 | 88.3 | 87.3* | 6.7-15.3 ms | 85-286 KB |
| TC-ResNet8 + log-mel-40 | 99.3 | 97.3 | 93.7 | 87.7 | 66.3 | 10.2-18.8 ms | 90-291 KB |
| DS-CNN + MFCC-13 | 95.7 | 92.7 | 91.7 | 86.7 | 83.0* | 16.7-26.3 ms | 86-348 KB |
| DS-CNN + log-mel-40 | 95.0 | 14.3 | 77.0 | 72.7 | 63.0* | 56-66 ms | 179-441 KB |
| BC-ResNet-1 (both) | 16-71 | 31-69 | 45-55 | 8-33 | fails | 28-63 ms | 86-224 KB |

\* trained 45 epochs; 15 epochs left DS-CNN at 33% (convergence, not capacity). Front-end: ~70 ms per 1 s.

## Fraud-context detection on held-out dialogues (F1, `results/dialogue_eval*.json`)

| Condition | 100 | 300 | 1000 | 2000 | 4055 |
|---|---|---|---|---|---|
| Reference text restricted to tier | 0.889 | 0.933 | 0.949 | 0.949 | 0.949 |
| TC-ResNet8 + MFCC-13, int8 | 0.880 | 0.957 | 0.949 | 0.957 | 0.949* |
| DS-CNN + MFCC-13, int8 | 0.896 | 0.926 | 0.949 | 0.949 | 0.949* |
| DS-CNN + log-mel-40, int8 | 0.850 | - | 0.957 | 0.917 | 0.881* |

Full-text ceiling: 0.949 [0.89-1.00]. CI width about +/-0.06 (49 dialogues): differences between the
good models are not significant.

**On-device end-to-end** (TC-ResNet8 + MFCC-13, 4055 words, 10,329 dialogue words recognized on the
ESP32-S3): word accuracy 79.4% (OOV included), fraud F1 0.949 [0.88-1.00], recall 100%,
0% false alarms on benign calls, median detection delay 0 turns. Identical to the esp-ppq simulation.

## Findings

1. The ~300-word limit is not a hardware limit: an ESP32-S3 recognizes 4055 words at 87% (95% in-vocab)
   with 15 ms inference and <300 KB RAM, and the fraud context survives intact.
2. Fraud context saturates near 1000 words; below 300 words the loss shows as false alarms on
   legitimate calls (23-33% at 100 words).
3. MFCC-13 is robust to int8 at every tier; log-mel-40 degrades in int8 at large vocabularies.
4. TC-ResNet8 converges fastest and is the most int8-friendly; BC-ResNet-1 (fewest parameters) does
   not survive int8 on ESP-DL.
5. Large class counts need esp-ppq equalization (without it, int8 at 1121 words fell to 19.5%).

## Limitations

- TTS audio with two voices; human recordings of the scripts are pending.
- Oracle word segmentation from TTS word timings; no on-device VAD/segmentation yet.
- Fraud detector runs on the PC (bag-of-words); 50% false alarms on benign_hard calls even with
  perfect text: a detector limit, not a recognizer limit.
- Dialogue scripts and labels authored by an assistant; risk_turn needs independent human review.
