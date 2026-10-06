#!/usr/bin/env bash
# Trains every (front-end, tier) word classifier, one at a time: the CPU has 4 physical
# cores and parallel jobs slow each other down more than they gain.
set -euo pipefail
cd "$(dirname "$0")/../train"
PY=../.venv/Scripts/python
TIERS="${TIERS:-50 100 200 300 500 1121}"
FEATURES="${FEATURES:-mfcc13 logmel40}"
mkdir -p ../models/logs
for tier in $TIERS; do
  for feature in $FEATURES; do
    log="../models/logs/kws_${feature}_t${tier}.log"
    if $PY train_kws.py --feature "$feature" --tier "$tier" > "$log" 2>&1; then
      echo "done $feature t$tier: $(tail -n 1 "$log" | cut -c1-220)"
    else
      echo "FAILED $feature t$tier (see $log)"
    fi
  done
done
