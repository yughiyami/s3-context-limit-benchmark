#!/usr/bin/env bash
# Phase F0: host-build word error rate of Oído's Spanish model on the MLS / FLEURS 400-utterance subsets.
# Run inside WSL: bash /mnt/d/proyectos/proyecto/s3-context-limit-benchmark/f0/host_wer.sh
set -euo pipefail
BENCH=/mnt/d/proyectos/proyecto/s3-context-limit-benchmark
M=$BENCH/data/f0/manifests
OUT=$BENCH/results/f0
mkdir -p "$OUT"
cd /mnt/d/proyectos/proyecto/third_party/oido/esp32/host
for mode in greedy lm; do
  extra=()
  if [ "$mode" = lm ]; then extra=(--lm ../../models/oido_es.tlm --beam 4); fi
  echo "== $mode"
  ~/oido-venv/bin/python eval_engine.py ../../models/oido_es.tnm --sets --manifest "$M/test_mls_400.jsonl" \
    "$M/test_fleurs_400.jsonl" --lang es --procs 8 "${extra[@]}" --dump "$OUT/host_$mode" 2>&1 \
    | grep -E 'WER|^\{' | tee "$OUT/host_$mode.txt"
done
