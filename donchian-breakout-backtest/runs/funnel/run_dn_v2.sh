#!/usr/bin/env bash
# Donchian futures v2 15m (4,608 configs per market) on RTY, YM, GC, CL, 6E:
# develop -> validate -> luck benchmark -> export to the results site. No holdout.
set -uo pipefail
W=${W:-8}
for sym in rty ym gc cl 6e; do
  id=dn_${sym}_v2_15m
  cfg=configs/funnel/dn_funnel_${sym}_v2_15m.yaml
  echo "=== $id develop $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_dn_funnel.py develop --experiment-id $id --config $cfg --n-workers $W || { echo "develop failed: $id"; continue; }
  echo "=== $id validate $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_dn_funnel.py validate --experiment-id $id --config $cfg --n-workers $W || true
  echo "=== $id luck $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_dn_random_benchmark.py --experiment-id $id --config $cfg || true
  echo "=== $id export $(date -u +%FT%TZ)"
  .venv/bin/python scripts/export_results_json.py --experiment-id $id --config $cfg --variant 15m || true
  python3 ../futures-results/build.py || true
  echo "=== $id done $(date -u +%FT%TZ)"
done
