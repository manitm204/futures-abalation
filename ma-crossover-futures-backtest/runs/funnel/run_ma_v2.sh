#!/usr/bin/env bash
# MA crossover futures v2 (2,916 configs per market, 5m + 15m + 1h in one run) on GC, CL, 6E:
# develop -> validate -> luck benchmark -> export to the results site. No holdout.
set -uo pipefail
W=${W:-8}
for sym in gc cl 6e; do
  id=ma_${sym}_v2
  cfg=configs/funnel/ma_funnel_${sym}_v2.yaml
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
