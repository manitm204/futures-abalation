"""Robustness review of the two MA crossover v2 validation passers (GC 15m EMA 3/610, CL 1h SMA 21/34).

User request 2026-12-01 ("do steps 1-3"), before any holdout read. Development + validation data only
(load_phase_bars(..., "validation") stops at 2024-12-31); logged to the data-access ledger as
`ma_v2_picks_review`. Nothing here touches 2025+.

  1. Neighbours on validation: every stage-4 local move (one setting nudged) and every single-axis grid swap
     (other MA type, direction, hold, stop, filter, bar size, next fast / slow length), scored on dev AND val.
  2. Pick diagnostics: P&L by side (long / short) and by calendar year, share of net profit from the top 5
     trades, costs at 1x / 1.5x / 2x / 3x, and (GC) the fast EMA swapped for the raw close, slow length
     400-900 and ADX 20-30; (CL) Topstep-hours execution of the overnight hold.
  3. (export) Each pick's trades at 1 micro ($1.00 round trip) into ../portfolio-backtest review_v1/trades for
     the book correlation check (scripts/book_corr_ma_v2_picks.py there), 2018-2024 only.

Output: runs/funnel/ma_v2_picks_review/{neighbours.csv, review.json}
"""

from __future__ import annotations

import json
from dataclasses import replace
from datetime import date
from pathlib import Path

import numpy as np
import polars as pl

from scripts.run_ma_funnel import _params, _select_space
from src.data.aggregation import aggregate_bars
from src.data.futures import CONTRACT_SPECS
from src.analysis.daily_performance import daily_equity, window_metrics
from src.experiments.data_access import load_phase_bars
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.experiments.funnel_prep import _metric_kwargs
from src.experiments.funnel_robustness import local_perturbations_ma
from src.experiments.ma_integrity import check_sim_integrity
from src.strategies.ma_futures.backtest import MAData, scale_variable_costs, simulate_ma
from src.strategies.ma_futures.config import FAST_LENGTHS_V2, FILTERS_V2, SLOW_LENGTHS_V2, TIMEFRAMES_V2
from src.utils.serialization import atomic_write_json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "runs" / "funnel" / "ma_v2_picks_review"
TRADES = ROOT.parent / "portfolio-backtest" / "runs" / "portfolio" / "review_v1" / "trades"
CMD = "ma_v2_picks_review"
PICKS = {
    "GC": {"run": "ma_gc_v2", "stem": "ma_gc_v2_ema3_610"},
    "CL": {"run": "ma_cl_v2", "stem": "ma_cl_v2_sma21_34"},
}
KEEP = ("net_return", "sharpe", "max_drawdown", "profit_factor", "n_completed_trades", "exposure")


def _pick(run: str) -> dict:
    e = ROOT / "runs" / "funnel" / run
    val = json.loads((e / "validation_results.json").read_text())["results"]
    passed = [r for r in val if r["status"] == "pass"]
    assert len(passed) == 1, run
    params = {c["config_id"]: c["params"] for c in json.loads((e / "frozen_representatives.json").read_text())["candidates"]}
    return {"config_id": passed[0]["config_id"], "params": params[passed[0]["config_id"]], "val": passed[0]["metrics"]}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    review, nb_rows = {}, []
    for sym, meta in PICKS.items():
        fcfg = load_funnel_config(ROOT / f"configs/funnel/ma_funnel_{sym.lower()}_v2.yaml")
        _select_space(fcfg)
        ec = load_execution_config(fcfg)
        eq0, mk = ec.starting_equity, _metric_kwargs(fcfg)
        dev, vw = fcfg.data.development, fcfg.data.validation
        m1, info = load_phase_bars(fcfg, sym, "validation", command=CMD, experiment_id=meta["run"])
        assert str(info["phase_end"]) <= "2024-12-31", info["phase_end"]
        datas = {tf: MAData(aggregate_bars(m1, timeframe=tf)) for tf in TIMEFRAMES_V2}
        pk = _pick(meta["run"])
        base = _params(pk["params"])

        def run(p, ecx=ec):
            d = datas[p.timeframe]
            sim = simulate_ma(d, p, exec_config=ecx, starting_equity=eq0)
            eq = daily_equity(sim, d, eq0)
            w = {}
            for name, (a, b) in {"dev": (dev.start, dev.end), "val": (vw.start, vw.end),
                                 "all": (dev.start, vw.end)}.items():
                m, _ = window_metrics(sim, d, eq, start=a, end=b, starting_equity=eq0, **mk)
                w[name] = {k: m.get(k) for k in KEEP} | ({"year_return": m.get("year_return"),
                                                          "year_sharpe": m.get("year_sharpe")} if name == "all" else {})
            return sim, d, w

        sim, d, w = run(base)
        for k in ("sharpe", "net_return", "n_completed_trades"):
            assert abs((w["val"][k] or 0) - (pk["val"][k] or 0)) < 1e-9, (sym, k, w["val"][k], pk["val"][k])
        issues = check_sim_integrity(sim, d, ec, base)
        assert not issues, issues

        # ---- 1. neighbours: local moves + single-axis grid swaps
        lcfg = fcfg.parameter_stability.local
        moves = [("local", lab, q) for lab, q in local_perturbations_ma(base, lcfg)]
        grid_alts = {
            "ma_type": [("ma_type", v) for v in ("EMA", "SMA") if v != base.ma_type],
            "direction": [("direction", v) for v in ("long", "short", "both") if v != base.direction],
            "hold": [("hold", v) for v in ("session", "overnight") if v != base.hold],
            "stop": [("stop_atr", v) for v in (None, 1.5, 3.0) if v != base.stop_atr],
            "timeframe": [("timeframe", v) for v in TIMEFRAMES_V2 if v != base.timeframe],
        }
        for ax, alts in grid_alts.items():
            for field, v in alts:
                moves.append(("grid", f"{ax}={v}", replace(base, **{field: v})))
        for f in FILTERS_V2:
            q = replace(base, min_adx=float(f[3:]) if f.startswith("adx") else None,
                        min_sep_atr=float(f[3:]) if f.startswith("sep") else None)
            if (q.min_adx, q.min_sep_atr) != (base.min_adx, base.min_sep_atr):
                moves.append(("grid", f"filter={f}", q))
        for field, axis in (("fast_length", FAST_LENGTHS_V2), ("slow_length", SLOW_LENGTHS_V2)):
            i = axis.index(getattr(base, field))
            for j in (i - 1, i + 1):
                if 0 <= j < len(axis):
                    q = replace(base, **{field: axis[j]})
                    if q.fast_length < q.slow_length:
                        moves.append(("grid", f"{field}={axis[j]}", q))
        nb_rows.append({"market": sym, "kind": "pick", "move": "(pick)",
                        **{f"{p}_{k}": w[p][k] for p in ("dev", "val") for k in KEEP}})
        for kind, lab, q in moves:
            _, _, wq = run(q)
            nb_rows.append({"market": sym, "kind": kind, "move": lab,
                            **{f"{p}_{k}": wq[p][k] for p in ("dev", "val") for k in KEEP}})

        # ---- 2. diagnostics
        ts = np.asarray(d.ts).astype("datetime64[ns]")
        sd = d.session_date[sim.entry_idx]
        pnl, side = sim.realized_pnl, sim.side
        win = {"dev": (sd >= np.datetime64(dev.start)) & (sd <= np.datetime64(dev.end)),
               "val": (sd >= np.datetime64(vw.start)) & (sd <= np.datetime64(vw.end))}
        by_side = {p: {"long": {"n": int((m & (side > 0)).sum()), "pnl": float(pnl[m & (side > 0)].sum())},
                       "short": {"n": int((m & (side < 0)).sum()), "pnl": float(pnl[m & (side < 0)].sum())}}
                   for p, m in win.items()}
        top5 = {}
        for p, m in win.items():
            x = np.sort(pnl[m])[::-1]
            top5[p] = float(x[:5].sum() / x.sum()) if x.sum() > 0 else None
        costs = {}
        for mult in (1.0, 1.5, 2.0, 3.0):
            _, _, wc = run(base, scale_variable_costs(ec, mult))
            costs[f"{mult:g}x"] = {p: {k: wc[p][k] for k in ("net_return", "sharpe", "profit_factor")} for p in ("dev", "val")}
        variants = {}
        if sym == "GC":
            vs = [("fast = raw close", replace(base, fast_length=1))]
            vs += [(f"slow {s}", replace(base, slow_length=s)) for s in (400, 500, 610, 700, 800, 900)]
            vs += [(f"ADX >= {a:g}", replace(base, min_adx=a)) for a in (20.0, 22.5, 25.0, 27.5, 30.0)]
            vs += [("long only", replace(base, direction="long")), ("short only", replace(base, direction="short"))]
        else:
            vs = [(f"fast {f} / slow {s}", replace(base, fast_length=f, slow_length=s))
                  for f, s in ((15, 34), (18, 34), (21, 34), (24, 34), (21, 28), (21, 40), (21, 48), (13, 21), (34, 55))]
        for lab, q in vs:
            _, _, wv = run(q)
            variants[lab] = {p: {k: wv[p][k] for k in ("net_return", "sharpe", "profit_factor", "n_completed_trades")}
                             for p in ("dev", "val")}
        topstep = None
        if base.hold == "overnight":
            from src.strategies.ma_futures.topstep import GlobexBars, simulate_ma_topstep
            tsim = simulate_ma_topstep(d, GlobexBars(m1), base, exec_config=ec, starting_equity=eq0)
            teq = daily_equity(tsim, d, eq0)
            topstep = {p: {k: window_metrics(tsim, d, teq, start=a, end=b, starting_equity=eq0, **mk)[0].get(k)
                           for k in ("net_return", "sharpe", "profit_factor", "n_completed_trades", "max_drawdown")}
                       for p, (a, b) in {"dev": (dev.start, dev.end), "val": (vw.start, vw.end)}.items()}
            export_sim = tsim
        else:
            export_sim = sim

        # ---- 3. export trades (1 micro, $1.00 round trip), 2018-2024
        mult = CONTRACT_SPECS[sym].multiplier
        s_ = export_sim
        n_ct = np.rint(s_.quantity / mult)
        gross = s_.side * (s_.exit_px - s_.entry_px) * mult
        done = ~s_.forced_close
        tdf = pl.DataFrame({"session": d.session_date[s_.entry_idx][done], "entry_ts": ts[s_.entry_idx][done],
                            "exit_ts": ts[s_.exit_idx][done], "side": s_.side[done].astype(int),
                            "contracts_research": n_ct[done].astype(int),
                            "pnl_full_net": (gross - 2 * ec.commission_per_contract)[done],
                            "pnl_micro": (gross / 10.0 - 1.00)[done],
                            "exit_reason": [str(x) for x in s_.exit_reason[done]]})
        tdf.write_parquet(TRADES / f"{meta['stem']}.parquet")
        (TRADES / f"{meta['stem']}.json").write_text(json.dumps({
            "kind": "ma", "run_id": meta["run"], "symbol": sym, "timeframe": base.timeframe, "params": pk["params"],
            "execution": "topstep" if topstep else "session", "minutes": False,
            "last_session": str(d.session_date[-1]), "n_trades": tdf.height,
            "sessions": [str(x) for x in np.unique(d.session_date)]}))

        review[sym] = {"config_id": pk["config_id"], "params": pk["params"], "metrics": w, "by_side": by_side,
                       "top5_share_of_profit": top5, "costs": costs, "variants": variants, "topstep": topstep,
                       "data_end": str(d.session_date[-1])}
        print(f"{sym}: done ({len(moves)} neighbour moves, {len(vs)} variants)", flush=True)

    pl.DataFrame(nb_rows).write_csv(OUT / "neighbours.csv")
    atomic_write_json(OUT / "review.json", review)


if __name__ == "__main__":
    main()
