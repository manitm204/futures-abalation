#!/usr/bin/env bash
# Fibonacci pullback (VER=v1: 5,184 configs, 5m+15m; VER=v2: 8,400, RTY 15m):
# develop -> validate -> luck benchmark -> export to the results site. No holdout.
# Usage: VER=v2 SYMS="rty" bash runs/funnel/run_fb.sh   (run from the project root, through systemd-run --user)
set -uo pipefail
W=${W:-8}
VER=${VER:-v1}
for sym in ${SYMS:-nq}; do
  id=fb_${sym}_${VER}
  cfg=configs/funnel/fb_funnel_${sym}_${VER}.yaml
  echo "=== $id develop $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_fb_funnel.py develop --experiment-id $id --config $cfg --n-workers $W || { echo "develop failed: $id"; continue; }
  echo "=== $id validate $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_fb_funnel.py validate --experiment-id $id --config $cfg --n-workers $W || true
  echo "=== $id luck $(date -u +%FT%TZ)"
  .venv/bin/python scripts/run_fb_random_benchmark.py --experiment-id $id --config $cfg || true
  echo "=== $id export $(date -u +%FT%TZ)"
  .venv/bin/python scripts/export_results_json.py --experiment-id $id --config $cfg || true
  python3 ../futures-results/build.py || true
  echo "=== $id done $(date -u +%FT%TZ)"
done
