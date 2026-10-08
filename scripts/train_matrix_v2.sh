#!/usr/bin/env bash
# Corpus v2 matrix: every (arch, front-end, tier) word classifier, one at a time on the GPU.
set -euo pipefail
cd "$(dirname "$0")/../train"
export S3B_CORPUS=v2
PY=../.venv/Scripts/python
ARCHS="${ARCHS:-tcresnet8 dscnn bcresnet1}"
FEATURES="${FEATURES:-mfcc13 logmel40}"
TIERS="${TIERS:-100 300 1000 2000 4055}"
mkdir -p ../models/v2/logs
for arch in $ARCHS; do
  for feature in $FEATURES; do
    for tier in $TIERS; do
      log="../models/v2/logs/${arch}_${feature}_t${tier}.log"
      if $PY train_kws.py --arch "$arch" --feature "$feature" --tier "$tier" --steps 300 > "$log" 2>&1; then
        echo "done $arch $feature t$tier: $(tail -n 1 "$log" | cut -c1-200)"
      else
        echo "FAILED $arch $feature t$tier (see $log)"
      fi
    done
  done
done
