# Corpus v2 word classifiers on ESP32-S3 (int8)

S3 acc: first 300 test windows (SE ~2 pts). in-vocab excludes words never seen in training. Fraud F1: online dialogue detection on 49 test dialogues x 2 voices, float model (95% bootstrap CI). `_e45`: trained 45 epochs instead of 15.

| Model | S3 acc | S3 in-vocab | Inference ms | Model RAM KB | Flash KB | Fraud F1 (float) |
|---|---|---|---|---|---|---|
| bcresnet1_logmel40_t100 | 15.7 | 0.0 | 58.5 | 119 | 92 | 0.873 [0.78-0.94] |
| bcresnet1_logmel40_t300 | 31.3 | 1.5 | 59.1 | 127 | 99 | 0.923 [0.85-0.97] |
| bcresnet1_logmel40_t1000 | 45.3 | 35.6 | 60.8 | 157 | 125 | 0.924 [0.84-0.98] |
| bcresnet1_logmel40_t2000 | 8.3 | 5.0 | 62.8 | 187 | 160 | 0.737 [0.59-0.85] |
| bcresnet1_logmel40_t4055 | failed to run (device reset) | | | | | 0.000 [0.00-0.00] |
| bcresnet1_logmel40_t4055_e45 | failed to run (device reset) | | | | | 0.643 [0.51-0.75] |
| bcresnet1_mfcc13_t100 | 71.0 | 49.4 | 28.0 | 86 | 93 | 0.862 [0.77-0.93] |
| bcresnet1_mfcc13_t300 | 69.0 | 67.5 | 28.2 | 92 | 99 | 0.941 [0.87-0.99] |
| bcresnet1_mfcc13_t1000 | 54.7 | 51.7 | 29.7 | 121 | 124 | 0.940 [0.87-0.99] |
| bcresnet1_mfcc13_t2000 | 33.3 | 28.3 | 31.7 | 152 | 160 | 0.957 [0.90-0.99] |
| bcresnet1_mfcc13_t4055 | 6.7 | 7.3 | 35.5 | 224 | 231 | 0.164 [0.04-0.31] |
| bcresnet1_mfcc13_t4055_e45 | failed to run (device reset) | | | | | 0.932 [0.86-0.98] |
| dscnn_logmel40_t100 | 95.0 | 98.8 | 56.3 | 179 | 43 | 0.853 [0.75-0.93] |
| dscnn_logmel40_t300 | 14.3 | 21.1 | 56.8 | 192 | 56 | 0.966 [0.91-1.00] |
| dscnn_logmel40_t1000 | 77.0 | 86.9 | 58.5 | 243 | 103 | 0.949 [0.89-0.99] |
| dscnn_logmel40_t2000 | 72.7 | 78.3 | 60.9 | 305 | 169 | 0.932 [0.86-0.98] |
| dscnn_logmel40_t4055 | 21.3 | 23.3 | 65.9 | 441 | 306 | 0.000 [0.00-0.00] |
| dscnn_logmel40_t4055_e45 | 63.0 | 68.7 | 65.9 | 441 | 306 | 0.949 [0.88-1.00] |
| dscnn_mfcc13_t100 | 95.7 | 98.8 | 16.7 | 86 | 43 | 0.889 [0.80-0.96] |
| dscnn_mfcc13_t300 | 92.7 | 99.0 | 16.8 | 99 | 56 | 0.933 [0.85-0.98] |
| dscnn_mfcc13_t1000 | 91.7 | 95.3 | 18.5 | 146 | 103 | 0.941 [0.87-0.99] |
| dscnn_mfcc13_t2000 | 86.7 | 92.2 | 21.2 | 212 | 169 | 0.949 [0.88-1.00] |
| dscnn_mfcc13_t4055 | 33.0 | 36.0 | 26.3 | 348 | 306 | 0.273 [0.12-0.41] |
| dscnn_mfcc13_t4055_e45 | 83.0 | 90.5 | 26.3 | 348 | 306 | 0.949 [0.88-1.00] |
| tcresnet8_logmel40_t100 | 99.3 | 99.4 | 10.2 | 90 | 87 | 0.875 [0.78-0.94] |
| tcresnet8_logmel40_t300 | 97.3 | 97.4 | 10.7 | 100 | 97 | 0.918 [0.83-0.98] |
| tcresnet8_logmel40_t1000 | 93.7 | 97.5 | 12.2 | 136 | 133 | 0.949 [0.88-1.00] |
| tcresnet8_logmel40_t2000 | 87.7 | 92.6 | 14.4 | 186 | 183 | 0.948 [0.89-0.99] |
| tcresnet8_logmel40_t4055 | 66.3 | 72.4 | 18.8 | 291 | 288 | 0.948 [0.89-0.99] |
| tcresnet8_mfcc13_t100 | 98.3 | 100.0 | 6.7 | 85 | 85 | 0.873 [0.78-0.94] |
| tcresnet8_mfcc13_t300 | 94.7 | 95.9 | 7.1 | 95 | 95 | 0.949 [0.89-0.99] |
| tcresnet8_mfcc13_t1000 | 90.7 | 96.2 | 8.7 | 130 | 131 | 0.949 [0.88-1.00] |
| tcresnet8_mfcc13_t2000 | 88.3 | 92.2 | 10.9 | 181 | 182 | 0.957 [0.90-1.00] |
| tcresnet8_mfcc13_t4055 | 80.0 | 87.3 | 15.3 | 285 | 286 | 0.949 [0.88-1.00] |
| tcresnet8_mfcc13_t4055_e45 | 87.3 | 95.3 | 15.3 | 286 | 286 | 0.949 [0.88-1.00] |
