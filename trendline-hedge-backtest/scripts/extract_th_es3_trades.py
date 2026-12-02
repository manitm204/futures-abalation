"""Write ES Trendline Hedge v2 #3's trades in the portfolio-review format (1 micro each, $1.00 round trip) to
../portfolio-backtest/runs/portfolio/review_v1/trades/th_es_3.parquet (+ .json), for the book overlap check.
Covers 2018 through the last session, so it reads the ES holdout (already scored 2026-12-02 by
build_th_portfolio.py); logged as `extract_th_es3`. Nothing is re-picked from these trades.

  PYTHONPATH=. python scripts/extract_th_es3_trades.py
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import polars as pl

from scripts.run_th_funnel import _frames, _params, _select_space, _sha
from src.data.futures import CONTRACT_SPECS
from src.experiments.data_access import authorize_holdout_access
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.strategies.trendline_hedge.backtest import THData, simulate_th

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parent / "portfolio-backtest" / "runs" / "portfolio" / "review_v1" / "trades" / "th_es_3.parquet"

man = json.loads((ROOT / "runs/funnel/th_es_v2_picks/picks.json").read_text())
pick = next(p for p in man["picks"] if p["dev_order"] == 3)
sel = json.loads((ROOT / "runs/funnel/th_es_v2/selection_manifest.json").read_text())
fcfg = load_funnel_config(ROOT / "configs/funnel/th_funnel_es_v2.yaml")
_select_space(fcfg)
ec = load_execution_config(fcfg)
auth = authorize_holdout_access(manifest_sha256=hashlib.sha256((_sha(sel) + _sha(man)).encode()).hexdigest(),
                                confirm=True, command="extract_th_es3")
fr, info = _frames(fcfg, "ES", "holdout", command="extract_th_es3", experiment_id=man["experiment_id"],
                   authorization=auth)
data = THData(fr["ES|5min"])
sim = simulate_th(data, _params(pick["params"]), exec_config=ec, starting_equity=ec.starting_equity)
mult = CONTRACT_SPECS["ES"].multiplier
n_ct = np.rint(sim.quantity / mult)
gross = sim.side * (sim.exit_px - sim.entry_px) * mult
chk = float(np.max(np.abs(sim.realized_pnl / n_ct - (gross - 2 * ec.commission_per_contract))))
ts = np.asarray(data.bar_open).astype("datetime64[ns]")
sd = data.session_date
done = ~sim.forced_close
df = pl.DataFrame({"session": sd[sim.entry_idx][done], "entry_ts": ts[sim.entry_idx][done],
                   "exit_ts": ts[sim.exit_idx][done], "side": sim.side[done].astype(int),
                   "contracts_research": n_ct[done].astype(int),
                   "pnl_full_net": (gross - 2 * ec.commission_per_contract)[done],
                   "pnl_micro": (gross / 10.0 - 1.00)[done],
                   "exit_reason": [str(x) for x in sim.exit_reason[done]],
                   "setup": [str(x) for x in sim.setup[done]]})
df.write_parquet(OUT)
OUT.with_suffix(".json").write_text(json.dumps({
    "kind": "th", "run_id": "th_es_v2", "order": 3, "symbol": "ES", "timeframe": "5min",
    "params": pick["params"], "minutes": False, "last_session": info["actual_last_session"],
    "n_trades": df.height, "max_abs_check": chk,
    "sessions": [str(x) for x in np.unique(sd)]}))
print(f"th_es_3: {df.height} trades, micro total ${df['pnl_micro'].sum():,.0f}, check {chk:.3g}")
