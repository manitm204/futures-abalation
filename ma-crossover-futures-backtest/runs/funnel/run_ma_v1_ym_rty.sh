#!/usr/bin/env bash
# MA crossover futures v1 (5,184 configs per market, 5m + 15m in one run) on YM and RTY:
# develop -> validate -> luck benchmark -> export to the results site. No holdout.
set -uo pipefail
W=${W:-8}
for id in ma_ym_v1 ma_rty_v1; do
  sym=${id#ma_}; sym=${sym%%_*}
  cfg=configs/funnel/ma_funnel_${sym}_v1.yaml
  echo "=== $id develop $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_ma_funnel.py develop --experiment-id $id --config $cfg --n-workers $W || { echo "develop failed: $id"; continue; }
  echo "=== $id validate $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_ma_funnel.py validate --experiment-id $id --config $cfg --n-workers $W || true
  echo "=== $id luck $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_ma_random_benchmark.py --experiment-id $id --config $cfg || true
  echo "=== $id export $(date -u +%FT%TZ)"
  .venv/bin/python scripts/export_results_json.py --experiment-id $id --config $cfg || true
  python3 ../futures-results/build.py || true
  echo "=== $id done $(date -u +%FT%TZ)"
done
