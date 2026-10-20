# Phase F2: on-board cost versus depth (ESP32-S3, one core, 240 MHz)

Layer-dropped variants of Oído's Spanish Conformer-CTC (`f2/shrink_export.py`), untrained below 16 layers: their WER
is meaningless, but the compute per second of audio is exactly what a trained model of that size costs.
Same 12 F0 board clips (107.2 s), Oído file-mode firmware, `f0/board_f0.py` / `f2/rtf_sweep.py`.

| Layers | Decoding | RTF mean | RTF min-max | Min free PSRAM KB | Parameters |
|---|---|---|---|---|---|
| 16 | GRU LM, beam 4 | 2.061 | 2.00-2.14 | 223 | 13.1 M |
| 4 | GRU LM, beam 4 | 0.906 | 0.89-0.92 | 1968 | 4.10 M |

**Linear fit (two points, LM decoding):** RTF ≈ 0.52 + 0.096 × layers. Each Conformer layer costs ~0.096 s per
second of audio; the fixed part (front end, subsampling, head and the LM beam search) costs ~0.52.
With the LM, real time (RTF < 1) is reached only at **≤ 4–5 layers** on one core.

**Implication for the protocol.** The 8-layer student planned for F2 would run at RTF ≈ 1.29 with the LM. Options,
to be decided with the missing measurements:
1. greedy decoding (no LM): removes the beam-search part of the 0.52 fixed cost (pending: `rtf_L*_greedy`);
2. the second core: split encoder and decoding across both cores (pipeline), roughly doubling throughput;
3. int4 weights (Oído's `nemo4_16` layout): less memory traffic from PSRAM per layer.

## Status

Interrupted at 13:45 on 2026-10-20: the USB connection to both boards dropped (COM9 and COM6 disappeared from
Windows during the L16 greedy run) and needs a physical reconnection. To resume (finished results are skipped):

```
.venv/Scripts/python f2/rtf_sweep.py --port COM9
```
