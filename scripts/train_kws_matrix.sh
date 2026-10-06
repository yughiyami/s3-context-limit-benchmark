#!/usr/bin/env bash
# Trains every (front-end, tier) word classifier: one queue per front-end, run in parallel.
set -euo pipefail
cd "$(dirname "$0")/../train"
PY=../.venv/Scripts/python
TIERS="${TIERS:-50 100 200 300 500 1121}"
mkdir -p ../models/logs
for feature in mfcc13 logmel40; do
  (
    for tier in $TIERS; do
      $PY train_kws.py --feature "$feature" --tier "$tier" > "../models/logs/kws_${feature}_t${tier}.log" 2>&1
      echo "done $feature t$tier: $(tail -1 "../models/logs/kws_${feature}_t${tier}.log" | cut -c1-200)"
    done
  ) &
done
wait
