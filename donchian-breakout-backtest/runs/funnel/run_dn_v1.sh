#!/usr/bin/env bash
# Donchian futures v1 (9,216 configs per bar size) on ES and NQ, 15m then 5m:
# develop -> validate -> luck benchmark -> export to the results site. No holdout.
set -uo pipefail
W=${W:-8}
for id in dn_es_v1_15m dn_nq_v1_15m dn_es_v1_5m dn_nq_v1_5m; do
  sym=${id#dn_}; sym=${sym%%_*}; tf=${id##*_}
  cfg=configs/funnel/dn_funnel_${sym}_v1_${tf}.yaml
  echo "=== $id develop $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_dn_funnel.py develop --experiment-id $id --config $cfg --n-workers $W || { echo "develop failed: $id"; continue; }
  echo "=== $id validate $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_dn_funnel.py validate --experiment-id $id --config $cfg --n-workers $W || true
  echo "=== $id luck $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_dn_random_benchmark.py --experiment-id $id --config $cfg || true
  echo "=== $id export $(date -u +%FT%TZ)"
  .venv/bin/python scripts/export_results_json.py --experiment-id $id --config $cfg --variant $tf || true
  python3 ../futures-results/build.py || true
  echo "=== $id done $(date -u +%FT%TZ)"
done
