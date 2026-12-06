"""Re-run chosen mean-reversion picks with NO overnight holds (flat at the session's last bar).

Development 2018-2022 and validation 2023-2024 only (no holdout bars are read).
Each pick is run twice with the same data and costs: as researched (overnight allowed) and intraday-only.

  PYTHONPATH=. .venv/bin/python scripts/run_mr_intraday_check.py OUT.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

from src.analysis.daily_performance import daily_equity, window_metrics
from src.data.aggregation import aggregate_bars
from src.experiments.data_access import load_phase_bars
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.experiments.funnel_prep import _metric_kwargs
from src.strategies.mean_reversion.backtest import MRData, MRParams, simulate_mean_reversion

ROOT = Path(__file__).resolve().parents[1]
FD = ROOT.parent / "futures-results" / "data"
# (market, config yaml, results json, order)
PICKS = [("ES", "es_v6_1h", "ES/portfolio_v6_1h_holdout", 8), ("ES", "es_v6_1h", "ES/portfolio_v6_1h_holdout", 15),
         ("NQ", "nq_v7_15m", "NQ/portfolio_v7_holdout", 119), ("NQ", "nq_v7_15m", "NQ/portfolio_v7_holdout", 1),
         ("YM", "ym_v7_15m", "YM/portfolio_v7_holdout", 51), ("YM", "ym_v7_15m", "YM/portfolio_v7_holdout", 9),
         ("RTY", "rty_v7_15m", "RTY/portfolio_v7_holdout", 141), ("RTY", "rty_v7_15m", "RTY/portfolio_v7_holdout", 47),
         ("GC", "gc_v6_15m", "GC/portfolio_v6_holdout", 15), ("GC", "gc_v6_15m", "GC/portfolio_v6_holdout", 17),
         ("CL", "cl_v7", "CL/portfolio_v7_holdout", 87), ("CL", "cl_v7", "CL/portfolio_v7_holdout", 73)]
KEEP = ("net_return", "sharpe", "max_drawdown", "profit_factor", "n_completed_trades", "win_rate", "exposure")


def main(out: str) -> None:
    res, cache = [], {}
    for sym, cfgname, src, order in PICKS:
        fcfg = load_funnel_config(ROOT / f"configs/funnel/mr_funnel_{cfgname}.yaml")
        ec = load_execution_config(fcfg)
        if sym not in cache:
            bars, _ = load_phase_bars(fcfg, sym, "validation", command="mr_intraday_check_devval",
                                      experiment_id="mr intraday-only check dev+val")
            cache[sym] = {}
            for tf in ("15min", "1h"):
                cache[sym][tf] = MRData(aggregate_bars(bars, timeframe=tf))
        leg = next(l for l in json.load(open(FD / f"{src}.json"))["legs"] if l["order"] == order)
        s = leg["settings"]
        sl = s["stop_atr_multiple"]
        p = MRParams(sym, s["timeframe"], s["mean_type"], int(s["mean_lookback"]), int(s["std_lookback"]),
                     float(s["entry_z"]), float(s["exit_z"]), int(s["max_holding_bars"]), "none",
                     s["entry_confirmation"], 0, None if sl in ("none", None) else float(sl))
        data = cache[sym][s["timeframe"]]
        d, v = fcfg.data.development, fcfg.data.validation
        row = {"market": sym, "order": order, "settings": s}
        for lab, io in (("orig", False), ("intraday", True)):
            sim = simulate_mean_reversion(data, p, exec_config=ec, starting_equity=ec.starting_equity, intraday_only=io)
            eq = daily_equity(sim, data, ec.starting_equity)
            for w, (a, b) in (("dev", (d.start, d.end)), ("val", (v.start, v.end))):
                m, _ = window_metrics(sim, data, eq, start=a, end=b, starting_equity=ec.starting_equity, **_metric_kwargs(fcfg))
                row[f"{lab}_{w}"] = {k: float(m[k]) for k in KEEP}
            ex = {}
            for r in sim.exit_reason:
                ex[r] = ex.get(r, 0) + 1
            row[f"{lab}_exits"] = ex
            if lab == "orig":
                ent = np.array([data.session_date[i] for i in sim.entry_idx]); xt = np.array([data.session_date[i] for i in sim.exit_idx])
                row["overnight_trades"] = int((ent != xt).sum()); row["trades_total"] = int(len(ent))
                row["overnight_pnl_share"] = float(sim.realized_pnl[ent != xt].sum() / sim.realized_pnl.sum()) if sim.realized_pnl.sum() else None
        res.append(row)
        o, i = row["orig_val"], row["intraday_val"]
        print(sym, order, "dev %.2f->%.2f | val %.2f->%.2f | trades %d (overnight %d)" % (
            row["orig_dev"]["sharpe"], row["intraday_dev"]["sharpe"], o["sharpe"], i["sharpe"], row["trades_total"], row["overnight_trades"]), flush=True)
    Path(out).write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
