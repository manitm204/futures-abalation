#!/usr/bin/env bash
# FVG v1: all 52 frozen NQ picks, unchanged rules, on ES / YM / RTY. Development + validation only (no holdout).
set -euo pipefail
for s in ES YM RTY; do
  echo "=== $s $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_fv_transfer_check.py --manifest runs/funnel/fv_nq_v1/frozen_representatives.json \
      --config configs/funnel/fv_funnel_nq_v1.yaml --symbol $s --workers 4 --tag all52
done
echo "=== done $(date -u +%FT%TZ)"
