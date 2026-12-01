"""Robustness of the 3 holistic MA picks (NQ, long, overnight) under Topstep execution, 2018-2026.

  1. neighbours: every one-setting move (fast/slow +-20% and +-1 bar, stop +-0.5 ATR / none / other grid stop,
     ADX +-5 / off / 20 / 30, EMA<->SMA) -> full-period and holdout Sharpe, share profitable;
  2. luck: random long trades (research execution, same time in market, same trade lengths) over 2018-2026 and
     over the holdout alone, 300 runs each -> share of random runs the pick beats;
  3. costs: Topstep execution at 2x and 3x costs.
  4. trades of each pick in the portfolio-review format (1 micro, $1.00 round trip, true clock times) for the book check.
Reads the holdout (already used for this family); logged as `ma_top3_robust`.
"""

from __future__ import annotations

import json
import zlib
from dataclasses import replace
from datetime import date
from pathlib import Path

import numpy as np
import polars as pl

from scripts.run_ma_overnight_picks import _cfg, _load, _sha
from src.analysis.daily_performance import daily_equity, window_metrics
from src.data.futures import CONTRACT_SPECS
from src.experiments.data_access import authorize_holdout_access
from src.experiments.funnel_config import load_execution_config
from src.experiments.funnel_prep import _metric_kwargs
from src.experiments.ma_random_entry import simulate_random_span
from src.strategies.ma_futures.backtest import MAParams, scale_variable_costs, simulate_ma
from src.strategies.ma_futures.topstep import simulate_ma_topstep
from src.utils.serialization import atomic_write_json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "runs" / "funnel" / "ma_top3_review"
TRADES = ROOT.parent / "portfolio-backtest" / "runs" / "portfolio" / "review_v1" / "trades"
PICKS = {
    "ma_nq_ema13_144": MAParams("NQ", "5min", "EMA", 13, 144, "long", "overnight", 1.5, None),
    "ma_nq_ema8_55": MAParams("NQ", "15min", "EMA", 8, 55, "long", "overnight", 1.5, None),
    "ma_nq_ema8_233": MAParams("NQ", "5min", "EMA", 8, 233, "long", "overnight", None, 20.0),
}

man = json.loads((OUT / "manifest_nq.json").read_text())
auth = authorize_holdout_access(manifest_sha256=_sha(man), confirm=True, command="ma_top3_robust")
fcfg = _cfg("nq")
ec = load_execution_config(fcfg)
eq0, mk = ec.starting_equity, _metric_kwargs(fcfg)
datas, gx, info = _load(fcfg, "NQ", "holdout", "ma_top3_robust", auth)
end = date.fromisoformat(info["actual_last_session"])
S, H = date(2018, 1, 1), fcfg.data.holdout.start


def met(sim, d, a, b):
    m, _ = window_metrics(sim, d, daily_equity(sim, d, eq0), start=a, end=b, starting_equity=eq0, **mk)
    return m


def moves(p: MAParams) -> list[tuple[str, MAParams]]:
    out = []
    for f in sorted({max(2, round(p.fast_length * 0.8)), p.fast_length - 1, p.fast_length + 1, round(p.fast_length * 1.2)}):
        if f != p.fast_length and f < p.slow_length:
            out.append((f"fast {f}", replace(p, fast_length=f)))
    for s in sorted({round(p.slow_length * 0.8), p.slow_length - 1, p.slow_length + 1, round(p.slow_length * 1.2)}):
        if s != p.slow_length and s > p.fast_length:
            out.append((f"slow {s}", replace(p, slow_length=s)))
    for st in sorted({x for x in ((p.stop_atr or 0) - 0.5, (p.stop_atr or 0) + 0.5, 1.5, 3.0) if x > 0} | {None}, key=lambda x: x or 99):
        if st != p.stop_atr:
            out.append((f"stop {st or 'none'}", replace(p, stop_atr=st)))
    for a in sorted({x for x in ((p.min_adx or 0) - 5, (p.min_adx or 0) + 5, 20.0, 30.0) if x >= 5} | {None}, key=lambda x: x or 0):
        if a != p.min_adx:
            out.append((f"adx {a or 'off'}", replace(p, min_adx=a)))
    out.append((f"{'SMA' if p.ma_type == 'EMA' else 'EMA'}", replace(p, ma_type="SMA" if p.ma_type == "EMA" else "EMA")))
    return out


report = {}
for name, p in PICKS.items():
    d = datas[p.timeframe]
    ts = simulate_ma_topstep(d, gx, p, exec_config=ec, starting_equity=eq0)
    base_full, base_hold = met(ts, d, S, end), met(ts, d, H, end)
    # 1. neighbours
    nb = []
    for lab, q in moves(p):
        s = simulate_ma_topstep(d, gx, q, exec_config=ec, starting_equity=eq0)
        mf, mh = met(s, d, S, end), met(s, d, H, end)
        nb.append({"move": lab, "full_sharpe": mf["sharpe"], "full_return": mf["net_return"], "full_pf": mf.get("profit_factor"),
                   "hold_sharpe": mh["sharpe"], "hold_return": mh["net_return"]})
    # 2. luck (research execution vs random long trades of the same lengths and time in market)
    rs = simulate_ma(d, p, exec_config=ec, starting_equity=eq0)
    luck = {}
    for lab, a in (("2018-2026", S), ("holdout", H)):
        m = met(rs, d, a, end)
        s64 = np.datetime64(a, "D")
        win = d.session_date[rs.entry_idx] >= s64
        lens = (rs.exit_idx[win] - rs.entry_idx[win] + 1).astype(np.int64)
        rng = np.random.default_rng([fcfg.seed, zlib.crc32(name.encode()), a.year])
        sh = np.array([np.nan if (x := met(simulate_random_span(d, "NQ", exec_config=ec, starting_equity=eq0, window_start=a,
                                                                window_end=end, exposure=m["exposure"], length_pool=lens,
                                                                p_long=1.0, rng=rng), d, a, end)["sharpe"]) is None else x
                       for _ in range(300)])
        luck[lab] = {"sharpe": m["sharpe"], "random_median": float(np.nanmedian(sh)), "random_p90": float(np.nanquantile(sh, 0.9)),
                     "beats": float(np.mean(np.nan_to_num(sh, nan=-np.inf) < m["sharpe"]))}
    # 3. costs
    cost = {}
    for x in (2.0, 3.0):
        s = simulate_ma_topstep(d, gx, p, exec_config=scale_variable_costs(ec, x), starting_equity=eq0)
        mf = met(s, d, S, end)
        cost[f"{x:g}x"] = {"sharpe": mf["sharpe"], "return": mf["net_return"], "pf": mf.get("profit_factor")}
    # 4. trades for the book check (1 micro each)
    mult = CONTRACT_SPECS["NQ"].multiplier
    gross = ts.side * (ts.exit_px - ts.entry_px) * mult
    done = ~ts.forced_close
    pl.DataFrame({"session": d.session_date[ts.entry_idx][done], "entry_ts": ts.entry_time[done],
                  "exit_ts": ts.exit_time[done] - np.timedelta64(1, "m"), "side": ts.side[done].astype(int),
                  "contracts_research": np.rint(ts.quantity / mult)[done].astype(int),
                  "pnl_full_net": (gross - 2 * ec.commission_per_contract)[done],
                  "pnl_micro": (gross / 10.0 - 1.00)[done],
                  "exit_reason": [str(x) for x in ts.exit_reason[done]]}).write_parquet(TRADES / f"{name}.parquet")
    (TRADES / f"{name}.json").write_text(json.dumps({
        "kind": "ma_topstep", "run_id": "ma_nq_v1", "symbol": "NQ", "timeframe": "1min", "params": p.__dict__,
        "last_session": info["actual_last_session"], "n_trades": int(done.sum()),
        "sessions": [str(x) for x in np.unique(d.session_date)]}))
    nbs = [r["full_sharpe"] for r in nb if r["full_sharpe"] is not None]
    nbh = [r["hold_sharpe"] for r in nb if r["hold_sharpe"] is not None]
    report[name] = {"params": p.__dict__, "full": {k: base_full[k] for k in ("net_return", "sharpe", "profit_factor", "max_drawdown")},
                    "hold": {k: base_hold[k] for k in ("net_return", "sharpe", "profit_factor", "max_drawdown")},
                    "neighbours": nb, "nb_summary": {"n": len(nb), "full_median_sharpe": float(np.median(nbs)),
                                                     "full_min_sharpe": float(np.min(nbs)),
                                                     "full_frac_profitable": float(np.mean([r["full_return"] > 0 for r in nb])),
                                                     "hold_median_sharpe": float(np.median(nbh)),
                                                     "hold_frac_profitable": float(np.mean([r["hold_return"] > 0 for r in nb]))},
                    "luck": luck, "costs": cost}
    r = report[name]
    print(f"\n== {name}: full SR {base_full['sharpe']:.2f} PF {base_full['profit_factor']:.2f} DD {base_full['max_drawdown']:.3f} | "
          f"hold SR {base_hold['sharpe']:.2f} ret {base_hold['net_return']:+.3f}")
    print(f"   neighbours ({len(nb)}): full median SR {r['nb_summary']['full_median_sharpe']:.2f} (min {r['nb_summary']['full_min_sharpe']:.2f}), "
          f"{100 * r['nb_summary']['full_frac_profitable']:.0f}% profitable; holdout median SR {r['nb_summary']['hold_median_sharpe']:.2f}, "
          f"{100 * r['nb_summary']['hold_frac_profitable']:.0f}% profitable")
    for x in nb:
        print(f"     {x['move']:<10} full SR {x['full_sharpe']:.2f} PF {x['full_pf']:.2f} | hold SR {x['hold_sharpe']:.2f}")
    for lab, v in luck.items():
        print(f"   luck {lab}: SR {v['sharpe']:.2f} vs random median {v['random_median']:.2f} (p90 {v['random_p90']:.2f}) -> beats {100 * v['beats']:.0f}%")
    print("   costs:", {k: f"SR {v['sharpe']:.2f} PF {v['pf']:.2f}" for k, v in cost.items()})
atomic_write_json(OUT / "robustness.json", report)
