#!/usr/bin/env bash
# Linreg & Trendlines v1 (2,808 configs per market, 5m + 15m in one run):
# develop -> validate -> luck benchmark -> export to the results site. No holdout.
# Usage: SYMS="nq" bash runs/funnel/run_lt_v1.sh   (run from the project root, through systemd-run --user)
set -uo pipefail
W=${W:-8}
for sym in ${SYMS:-nq}; do
  id=lt_${sym}_v1
  cfg=configs/funnel/lt_funnel_${sym}_v1.yaml
  echo "=== $id develop $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_lt_funnel.py develop --experiment-id $id --config $cfg --n-workers $W || { echo "develop failed: $id"; continue; }
  echo "=== $id validate $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_lt_funnel.py validate --experiment-id $id --config $cfg --n-workers $W || true
  echo "=== $id luck $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_lt_random_benchmark.py --experiment-id $id --config $cfg || true
  echo "=== $id export $(date -u +%FT%TZ)"
  .venv/bin/python scripts/export_results_json.py --experiment-id $id --config $cfg || true
  python3 ../futures-results/build.py || true
  echo "=== $id done $(date -u +%FT%TZ)"
done
