#!/usr/bin/env bash
set -euo pipefail
R=runs/funnel/fv_nq_v1; C=configs/funnel/fv_funnel_nq_v1.yaml
.venv/bin/python scripts/run_fv_funnel.py final-test --manifest $R/selection_manifest_with_nq.json --config $C --confirm-holdout-access
for s in es ym rty; do
  S=$(echo $s | tr a-z A-Z)
  .venv/bin/python scripts/run_fv_transfer_check.py --manifest $R/selection_manifest_with_$s.json --config $C --symbol $S --phases holdout --confirm-holdout-access --tag with_holdout
done
