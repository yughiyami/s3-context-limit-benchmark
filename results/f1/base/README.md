# F1 baseline: Oído Spanish (oido_es.tnm + LM, beam 4) before telephone adaptation

Host build, same subsets as F0. Telephone sets from `f1/make_tel_testsets.py` (seed salt "test", never used in
training); held-out = Opus 8 kbps "audio" mode, a codec configuration excluded from training.

| Condition | MLS 400 | FLEURS 333 |
|---|---|---|
| clean | 10.61 | 11.33 |
| telephone (training codec families) | 14.51 | 14.70 |
| held-out codec | 14.93 | 16.05 |

F1 gate: lower the telephone and held-out rows while clean rises by at most 1 point (<= 11.61 / 12.33).
