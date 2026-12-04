"""Write the trades of the Linreg & Trendlines holdout passers (NQ #93, ES #16, YM #6) for the strategy-family
review: every trade from 2018 through the last session, per 1 full contract (net of the assumed costs), to
runs/funnel/lt_{sym}_v1_picks/trades_{order}.parquet. It reads the holdout, already scored on 2026-12-03 by
build_lt_portfolio.py; logged as `extract_lt_trades`. Nothing is re-picked from these trades.

  PYTHONPATH=. python scripts/extract_lt_pick_trades.py
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np
import polars as pl

from scripts.run_lt_funnel import _frames, _params, _select_space, _sha
from src.data.futures import CONTRACT_SPECS
from src.experiments.data_access import authorize_holdout_access
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.strategies.linreg_trendlines.backtest import LTData, simulate_lt

ROOT = Path(__file__).resolve().parents[1]
PICKS = {"nq": 93, "es": 16, "ym": 6}

if __name__ == "__main__":
    for sym, order in PICKS.items():
        pdir = ROOT / f"runs/funnel/lt_{sym}_v1_picks"
        man = json.loads((pdir / "picks.json").read_text())
        pick = next(p for p in man["picks"] if p["dev_order"] == order)
        sel = json.loads((ROOT / f"runs/funnel/lt_{sym}_v1/selection_manifest.json").read_text())
        fcfg = load_funnel_config(ROOT / f"configs/funnel/lt_funnel_{sym}_v1.yaml")
        _select_space(fcfg)
        ec = load_execution_config(fcfg)
        auth = authorize_holdout_access(manifest_sha256=hashlib.sha256((_sha(sel) + _sha(man)).encode()).hexdigest(),
                                        confirm=True, command="extract_lt_trades")
        S = fcfg.symbol
        fr, info = _frames(fcfg, S, "holdout", command="extract_lt_trades", experiment_id=man["experiment_id"],
                           authorization=auth)
        p = _params(pick["params"])
        data = LTData(fr[f"{S}|{p.timeframe}"])
        sim = simulate_lt(data, p, exec_config=ec, starting_equity=ec.starting_equity)
        mult = CONTRACT_SPECS[S].multiplier
        n_ct = np.rint(sim.quantity / mult)
        net1 = sim.side * (sim.exit_px - sim.entry_px) * mult - 2 * ec.commission_per_contract
        chk = float(np.max(np.abs(sim.realized_pnl / n_ct - net1)))
        ts = np.asarray(data.bar_open).astype("datetime64[ns]")
        sd = data.session_date
        done = ~sim.forced_close
        df = pl.DataFrame({"session": sd[sim.entry_idx][done], "entry_ts": ts[sim.entry_idx][done],
                           "exit_ts": ts[sim.exit_idx][done], "side": sim.side[done].astype(int),
                           "contracts_research": n_ct[done].astype(int), "pnl_1ct_net": net1[done],
                           "exit_reason": [str(x) for x in sim.exit_reason[done]],
                           "setup": [str(x) for x in sim.setup[done]]})
        out = pdir / f"trades_{order}.parquet"
        df.write_parquet(out)
        print(f"{S} #{order}: {df.height} trades, total ${df['pnl_1ct_net'].sum():,.0f} per contract, "
              f"last session {info['actual_last_session']}, check {chk:.3g}")
