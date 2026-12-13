#!/usr/bin/env bash
# Gap fade v2 (NQ, 6,912 configs built from the v1 NQ validation clusters):
# develop -> validate -> luck benchmark -> export to the results site. No holdout.
# Usage: SYMS="nq" bash runs/funnel/run_gf_v2.sh   (run from the project root, through systemd-run --user)
set -uo pipefail
W=${W:-6}
for sym in ${SYMS:-nq}; do
  id=gf_${sym}_v2
  cfg=configs/funnel/gf_funnel_${sym}_v2.yaml
  echo "=== $id develop $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_gf_funnel.py develop --experiment-id $id --config $cfg --n-workers $W || { echo "develop failed: $id"; continue; }
  echo "=== $id validate $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_gf_funnel.py validate --experiment-id $id --config $cfg --n-workers $W || true
  echo "=== $id luck $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_gf_random_benchmark.py --experiment-id $id --config $cfg || true
  echo "=== $id export $(date -u +%FT%TZ)"
  .venv/bin/python scripts/export_results_json.py --experiment-id $id --config $cfg || true
  python3 ../futures-results/build.py || true
  echo "=== $id done $(date -u +%FT%TZ)"
done
