# Phase F2: on-board cost versus depth (ESP32-S3, one core, 240 MHz)

Layer-dropped variants of Oído's Spanish Conformer-CTC (`f2/shrink_export.py`), untrained below 16 layers: their WER
is meaningless, but the compute per second of audio is what a trained model of that size costs.
Same 12 F0 board clips (107.2 s), Oído file-mode firmware, `f0/board_f0.py` / `f2/rtf_sweep.py`.
Greedy = empty LM partition (CTC greedy); lm = GRU language model, beam 4.

| Layers | Decoding | RTF mean | RTF min-max | Min free PSRAM KB | Min free internal KB | Audio s | WER (untrained if < 16) |
|---|---|---|---|---|---|---|---|
| 16 | greedy | 1.864 | 1.79-1.90 | 235 | 72 | 107.2 | 15.3 |
| 16 | lm | 2.061 | 2.00-2.14 | 223 | 72 | 107.2 | 11.5 |
| 12 | greedy | 1.547 | 1.51-1.59 | 807 | 72 | 107.2 | 66.0 |
| 12 | lm | 1.710 | 1.66-1.75 | 794 | 72 | 107.2 | 54.5 |
| 10 | greedy | 1.380 | 1.35-1.42 | 1108 | 72 | 107.2 | 97.4 |
| 10 | lm | 1.470 | 1.44-1.50 | 1095 | 72 | 107.2 | 97.0 |
| 8 | greedy | 1.212 | 1.18-1.24 | 1379 | 72 | 107.2 | 99.1 |
| 8 | lm | 1.253 | 1.22-1.29 | 1396 | 72 | 107.2 | 99.6 |
| 6 | greedy | 1.042 | 1.02-1.07 | 1680 | 72 | 107.2 | 100.0 |
| 6 | lm | 1.084 | 1.06-1.11 | 1667 | 72 | 107.2 | 100.0 |
| 4 | greedy | 0.862 | 0.84-0.88 | 1980 | 72 | 107.2 | 100.0 |
| 4 | lm | 0.906 | 0.89-0.92 | 1968 | 72 | 107.2 | 100.0 |

## Fit (least squares over 6 depths)

| Decoding | RTF ≈ | Max residual | Deepest real-time (RTF < 1) |
|---|---|---|---|
| greedy | 0.539 + 0.0834 × layers | 0.011 | 5.5 layers |
| lm | 0.498 + 0.0982 × layers | 0.034 | 5.1 layers |

- The cost is almost perfectly linear in depth: each Conformer layer costs 0.083 s per second of audio; the fixed
  part (log-mel front end, convolutional subsampling, CTC head) costs ~0.54.
- The LM adds 0.04–0.20. On untrained models its cost is not representative (it depends on how many tokens the
  acoustic model emits), so the greedy line is the reliable one; the trained 16-layer model pays +0.20.
- Without the LM the 16-layer model loses 3.8 WER points (11.5 -> 15.3).
- Free PSRAM grows ~150 KB per layer removed (223 KB at 16 layers, ~2 MB at 4): room for the fraud detector (F6).

## Implication

On one core, real time needs **≤ 5 layers**; the 8-layer student would run at RTF 1.21. Shrinking depth alone does
not reach the target with acceptable accuracy (a 5-layer student keeps less than a third of the encoder). Next
levers, in order of expected gain:
1. **Second core**: pipeline the encoder layers (or encoder vs front end + decoding) across both cores. Ideal
   speed-up ×2: 16 layers -> ~0.93-1.03, 8-10 layers comfortably real time.
2. **Fixed-part cost** (0.54): profile front end and subsampling; it is paid at every depth.
3. **int4 weights** (Oído's `nemo4_16` layout): less PSRAM traffic per layer.
