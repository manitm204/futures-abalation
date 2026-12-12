#!/usr/bin/env bash
# Value area "80% rule" v1 (5,184 configs per market, 1-minute bars):
# develop -> validate -> luck benchmark -> export to the results site. No holdout.
# Usage: SYMS="es nq rty" bash runs/funnel/run_va_v1.sh   (run from the project root, through systemd-run --user)
set -uo pipefail
W=${W:-6}
for sym in ${SYMS:-es}; do
  id=va_${sym}_v1
  cfg=configs/funnel/va_funnel_${sym}_v1.yaml
  echo "=== $id develop $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_va_funnel.py develop --experiment-id $id --config $cfg --n-workers $W || { echo "develop failed: $id"; continue; }
  echo "=== $id validate $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_va_funnel.py validate --experiment-id $id --config $cfg --n-workers $W || true
  echo "=== $id luck $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_va_random_benchmark.py --experiment-id $id --config $cfg || true
  echo "=== $id export $(date -u +%FT%TZ)"
  .venv/bin/python scripts/export_results_json.py --experiment-id $id --config $cfg || true
  python3 ../futures-results/build.py || true
  echo "=== $id done $(date -u +%FT%TZ)"
done
