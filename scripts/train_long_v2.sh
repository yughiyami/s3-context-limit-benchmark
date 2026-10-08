#!/usr/bin/env bash
# Converged runs (3x epochs) for the largest tier, to separate capacity from convergence speed.
set -euo pipefail
cd "$(dirname "$0")/../train"
export S3B_CORPUS=v2
for spec in "dscnn mfcc13" "dscnn logmel40" "bcresnet1 mfcc13" "bcresnet1 logmel40" "tcresnet8 mfcc13"; do
  set -- $spec
  log="../models/v2/logs/${1}_${2}_t4055_e45.log"
  ../.venv/Scripts/python train_kws.py --arch "$1" --feature "$2" --tier 4055 --steps 300 --epochs 45 --suffix _e45 > "$log" 2>&1 \
    && echo "done $1 $2: $(tail -n 1 "$log" | cut -c1-220)" || echo "FAILED $1 $2"
done
