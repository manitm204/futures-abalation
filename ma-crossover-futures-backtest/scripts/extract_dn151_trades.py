"""Write NQ 15m #151's trades in the portfolio-review format (1 micro each, $1.00 round trip) to
../portfolio-backtest/runs/portfolio/review_v1/trades/dn_nq_151.parquet (+ .json), for the book
correlation check. Reads the holdout (inspected 2026-11-29); logged as `extract_151`."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import polars as pl

from scripts.run_dn_funnel import _frames, _params, _select_space, _sha
from src.data.futures import CONTRACT_SPECS
from src.experiments.data_access import authorize_holdout_access
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.strategies.donchian_futures.backtest import DNData, simulate_donchian

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT.parent / "portfolio-backtest" / "runs" / "portfolio" / "review_v1" / "trades" / "dn_nq_151.parquet"

sel = json.loads((ROOT / "runs/funnel/dn_nq_v1_15m/selection_manifest_151.json").read_text())
auth = authorize_holdout_access(manifest_sha256=_sha(sel), confirm=True, command="extract_151")
fcfg = load_funnel_config(ROOT / "configs/funnel/dn_funnel_nq_v1_15m.yaml")
_select_space(fcfg)
ec = load_execution_config(fcfg)
fr, info = _frames(fcfg, "NQ", "holdout", command="extract_151", experiment_id=sel["experiment_id"], authorization=auth)
data = DNData(fr["NQ|15min"])
sim = simulate_donchian(data, _params(sel["candidates"][0]["params"]), exec_config=ec, starting_equity=ec.starting_equity)
mult = CONTRACT_SPECS["NQ"].multiplier
n_ct = np.rint(sim.quantity / mult)
gross = sim.side * (sim.exit_px - sim.entry_px) * mult
chk = float(np.max(np.abs(sim.realized_pnl / n_ct - (gross - 2 * ec.commission_per_contract))))
ts = np.asarray(data.ts).astype("datetime64[ns]")
sd = data.session_date
done = ~sim.forced_close
df = pl.DataFrame({"session": sd[sim.entry_idx][done], "entry_ts": ts[sim.entry_idx][done],
                   "exit_ts": ts[sim.exit_idx][done], "side": sim.side[done].astype(int),
                   "contracts_research": n_ct[done].astype(int),
                   "pnl_full_net": (gross - 2 * ec.commission_per_contract)[done],
                   "pnl_micro": (gross / 10.0 - 1.00)[done],
                   "exit_reason": [str(x) for x in sim.exit_reason[done]]})
df.write_parquet(OUT)
OUT.with_suffix(".json").write_text(json.dumps({
    "kind": "dn", "run_id": "dn_nq_v1_15m", "order": 151, "symbol": "NQ", "timeframe": "15min",
    "params": sel["candidates"][0]["params"], "minutes": False, "last_session": info["actual_last_session"],
    "n_trades": df.height, "max_abs_check": chk,
    "sessions": [str(x) for x in np.unique(sd)]}))
print(f"dn_nq_151: {df.height} trades, micro total ${df['pnl_micro'].sum():,.0f}, check {chk:.3g}")
