#!/usr/bin/env bash
# Frozen gap-fade v2 picks: holdout (2025+) then beats-random (1,000 random runs each). Explicitly approved 2026-12-13.
set -uo pipefail
for id in gf_nq_v2 gf_rty_v2 gf_ym_v2; do
  .venv/bin/python scripts/run_gf_picks_holdout.py holdout --experiment-id $id --confirm-holdout-access || { echo "holdout failed: $id"; continue; }
  .venv/bin/python scripts/run_gf_picks_holdout.py luck --experiment-id $id --confirm-holdout-access || echo "luck failed: $id"
done
echo ALL_DONE
