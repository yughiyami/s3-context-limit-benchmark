#!/usr/bin/env bash
# Phase F1: host-build WER of a .tnm model on clean, telephone and held-out-codec test subsets (with the LM).
# Run inside WSL:  bash /mnt/d/proyectos/proyecto/s3-context-limit-benchmark/f1/eval_f1.sh <model.tnm> <tag>
set -euo pipefail
MODEL=$(realpath "$1"); TAG=$2
BENCH=/mnt/d/proyectos/proyecto/s3-context-limit-benchmark
F0=$BENCH/data/f0/manifests; T=$BENCH/data/f1/test
OUT=$BENCH/results/f1/$TAG
mkdir -p "$OUT"
cd /mnt/d/proyectos/proyecto/third_party/oido/esp32/host
for cond in clean tel held_out; do
  if [ "$cond" = clean ]; then M=("$F0/test_mls_400.jsonl" "$F0/test_fleurs_400.jsonl")
  else M=("$T/test_mls_400_$cond.jsonl" "$T/test_fleurs_400_$cond.jsonl"); fi
  echo "== $cond"
  ~/oido-venv/bin/python eval_engine.py "$MODEL" --sets --manifest "${M[@]}" --lang es --procs 8 \
    --lm ../../models/oido_es.tlm --beam 4 --dump "$OUT/$cond" 2>&1 | grep -E 'WER|^\{' | tee "$OUT/$cond.txt"
done
