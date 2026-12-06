"""Mean-reversion picks under Topstep hours (trade 18:00-16:10 ET, flat 16:10-18:00).

Development 2018-2022 and validation 2023-2024 only (no holdout bars are read).
Each pick runs as researched (overnight allowed). Every overnight hold is then rewritten:
sell at the 16:09 bar's close, buy back at the first bar opening at/after 18:00, one extra
round trip (1 tick/side slippage + commission), and the stop stays live on the 1-minute Globex
bars until the next 09:30 open (a gap through the stop fills at the worse open). The day-session
part of each trade is unchanged. Also run: intraday-only (flat at 16:00).

Control (the outside judge): the 18:00 -> 09:30 return on the nights each pick holds vs every
night in the same window (Welch t), and a matched random-night draw (10,000 draws, same count).

All P&L per ONE full contract with research costs ($2.50/side + 1 tick/side); micro $ = /10.
  PYTHONPATH=. .venv/bin/python scripts/run_mr_topstep_hours.py OUT.json
"""
from __future__ import annotations

import glob
import json
import sys
from datetime import date, datetime, time, timedelta
from pathlib import Path

import numpy as np
import pandas as pd
import polars as pl

from src.data.aggregation import aggregate_bars
from src.data.futures import CONTRACT_SPECS
from src.experiments.data_access import load_phase_bars
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.strategies.mean_reversion.backtest import MRData, MRParams, simulate_mean_reversion

ROOT = Path(__file__).resolve().parents[1]
FD = ROOT.parent / "futures-results" / "data"
PICKS = [("ES", "es_v6_1h", "ES/portfolio_v6_1h_holdout", 8), ("ES", "es_v6_1h", "ES/portfolio_v6_1h_holdout", 15),
         ("NQ", "nq_v7_15m", "NQ/portfolio_v7_holdout", 119), ("NQ", "nq_v7_15m", "NQ/portfolio_v7_holdout", 1),
         ("YM", "ym_v7_15m", "YM/portfolio_v7_holdout", 51), ("YM", "ym_v7_15m", "YM/portfolio_v7_holdout", 9),
         ("RTY", "rty_v7_15m", "RTY/portfolio_v7_holdout", 141), ("RTY", "rty_v7_15m", "RTY/portfolio_v7_holdout", 47),
         ("GC", "gc_v6_15m", "GC/portfolio_v6_holdout", 15), ("GC", "gc_v6_15m", "GC/portfolio_v6_holdout", 17),
         ("CL", "cl_v7", "CL/portfolio_v7_holdout", 87), ("CL", "cl_v7", "CL/portfolio_v7_holdout", 73)]
NY = "America/New_York"
END = date(2024, 12, 31)
WIN = {"dev": (date(2018, 1, 1), date(2022, 12, 31)), "val": (date(2023, 1, 1), END)}


def eth_bars(sym: str):
    fs = [f for f in sorted(glob.glob(str(ROOT / f"data/clean/symbol={sym}/timeframe=1min/year=*/month=*/part-0.parquet")))
          if int(f.split("year=")[1][:4]) <= END.year]
    df = pl.concat([pl.read_parquet(f, columns=["bar_open_ts_ny", "open", "low", "close"]) for f in fs]).sort("bar_open_ts_ny")
    ts = df["bar_open_ts_ny"].dt.replace_time_zone(None).to_numpy()
    return ts, df["open"].to_numpy(), df["low"].to_numpy(), df["close"].to_numpy()


def nights(eth, sessions):
    """Per session date d: (16:09 close, 18:00-reopen open, 09:30 next-session open, idx range of the night)."""
    ts, o, lo, c = eth
    out = {}
    for k in range(len(sessions) - 1):
        d, nd = sessions[k], sessions[k + 1]
        d64 = np.datetime64(d)
        a = np.searchsorted(ts, d64 + np.timedelta64(16 * 60 + 10, "m")) - 1          # last bar opening before 16:10
        b = np.searchsorted(ts, d64 + np.timedelta64(18 * 60, "m"))                    # first bar at/after 18:00
        e = np.searchsorted(ts, np.datetime64(nd) + np.timedelta64(9 * 60 + 30, "m"))  # 09:30 next session
        if a < 0 or b >= e or e >= len(ts) or ts[a] < d64 + np.timedelta64(15 * 60, "m"):
            continue
        out[d] = (c[a], o[b], o[e], b, e)
    return out


def sharpe_daily(pnl_by_day: pd.Series, days) -> float:
    s = pnl_by_day.reindex(days, fill_value=0.0)
    return float(s.mean() / s.std(ddof=1) * np.sqrt(252)) if s.std() > 0 else float("nan")


def summary(tr: pd.DataFrame, days, col: str) -> dict:
    out = {}
    for w, (a, b) in WIN.items():
        dd = [x for x in days if a <= x <= b]
        t = tr[(tr.exit_day >= a) & (tr.exit_day <= b)]
        p = t.groupby("exit_day")[col].sum()
        g, l = t[col][t[col] > 0].sum(), -t[col][t[col] < 0].sum()
        eq = p.reindex(dd, fill_value=0.0).cumsum()
        out[w] = {"sharpe": round(sharpe_daily(p, dd), 2), "pf": round(g / l, 2) if l > 0 else None, "trades": int(len(t)),
                  "net_micro": round(t[col].sum() / 10), "maxdd_micro": round(float((eq - eq.cummax()).min()) / 10)}
    return out


def main(out: str) -> None:
    res, cache = [], {}
    rng = np.random.default_rng(7)
    for sym, cfgname, src, order in PICKS:
        fcfg = load_funnel_config(ROOT / f"configs/funnel/mr_funnel_{cfgname}.yaml")
        ec = load_execution_config(fcfg)
        spec = CONTRACT_SPECS[sym]
        mult, tick = spec.multiplier, spec.tick_size
        rt_cost = 2 * tick * mult + 2 * ec.commission_per_contract  # one extra round trip, $ per contract
        if sym not in cache:
            bars, _ = load_phase_bars(fcfg, sym, "validation", command="mr_topstep_hours_devval",
                                      experiment_id="mr topstep-hours (18:00 re-entry) check dev+val")
            md = {tf: MRData(aggregate_bars(bars, timeframe=tf)) for tf in ("15min", "1h")}
            sessions = [pd.Timestamp(x).date() for x in md["15min"].days]
            eth = eth_bars(sym)
            nt = nights(eth, sessions)
            ngt = pd.Series({d: (v[2] - v[1]) for d, v in nt.items()})           # 18:00 -> 09:30, points
            ngt_ret = pd.Series({d: (v[2] - v[1]) / v[1] for d, v in nt.items()})
            cache[sym] = (md, sessions, eth, nt, ngt, ngt_ret)
        md, sessions, eth, nt, ngt, ngt_ret = cache[sym]
        ets, eo, elo, ec_ = eth
        leg = next(l for l in json.load(open(FD / f"{src}.json"))["legs"] if l["order"] == order)
        s = leg["settings"]
        sl = s["stop_atr_multiple"]
        p = MRParams(sym, s["timeframe"], s["mean_type"], int(s["mean_lookback"]), int(s["std_lookback"]),
                     float(s["entry_z"]), float(s["exit_z"]), int(s["max_holding_bars"]), "none",
                     s["entry_confirmation"], 0, None if sl in ("none", None) else float(sl))
        data = md[s["timeframe"]]
        sd = data.session_date.astype("datetime64[D]")
        rows = []
        sim = simulate_mean_reversion(data, p, exec_config=ec, starting_equity=ec.starting_equity)
        for k in range(len(sim.entry_idx)):
            ei, xi = int(sim.entry_idx[k]), int(sim.exit_idx[k])
            e_day, x_day = pd.Timestamp(sd[ei]).date(), pd.Timestamp(sd[xi]).date()
            if x_day > END:
                continue
            orig = (sim.exit_px[k] - sim.entry_px[k]) * mult - 2 * ec.commission_per_contract
            ts_pnl, held, stopped_on = orig, [], None
            if e_day != x_day:
                stop = float(sim.stop_level[k])
                i0, i1 = sessions.index(e_day), sessions.index(x_day)
                adj, extra = 0.0, 0.0
                for d in sessions[i0:i1]:
                    if d not in nt:
                        continue
                    c1609, o18, o930, b, e = nt[d]
                    held.append(d)
                    adj -= (o18 - c1609)          # the 16:10-18:00 move is no longer earned
                    extra += rt_cost              # sell 16:09, buy 18:00
                    if np.isfinite(stop):
                        hit = np.flatnonzero(elo[b:e] <= stop)
                        if len(hit):
                            j = b + hit[0]
                            fill = min(eo[j], stop) - tick
                            # P&L to here: research path up to this night (orig to now unknown) -> rebuild directly:
                            # entry .. this night's stop, with the gaps removed for the nights before it
                            stopped_on = (d, fill)
                            break
                if stopped_on is not None:
                    # direct rebuild: entry fill -> stop fill, minus every removed 16:10-18:00 gap, minus costs
                    ts_pnl = (stopped_on[1] - sim.entry_px[k]) * mult + adj * mult - 2 * ec.commission_per_contract - extra
                else:
                    ts_pnl = orig + adj * mult - extra
            rows.append({"entry_day": e_day, "exit_day": x_day, "orig": orig, "topstep": ts_pnl, "overnight": e_day != x_day,
                         "nights": held, "overnight_stop": stopped_on is not None})
        tr = pd.DataFrame(rows)
        isim = simulate_mean_reversion(data, p, exec_config=ec, starting_equity=ec.starting_equity, intraday_only=True)
        irows = []
        for k in range(len(isim.entry_idx)):
            x_day = pd.Timestamp(sd[int(isim.exit_idx[k])]).date()
            if x_day <= END:
                irows.append({"exit_day": x_day, "intraday": (isim.exit_px[k] - isim.entry_px[k]) * mult - 2 * ec.commission_per_contract})
        itr = pd.DataFrame(irows)
        days = [d for d in sessions if d <= END]
        # control: 18:00->09:30 return on held nights vs all nights (dev+val)
        held = sorted({d for L in tr.nights for d in L})
        allr = ngt_ret[[d for d in ngt_ret.index if d <= END]]
        hr = allr.reindex(held).dropna()
        welch = (hr.mean() - allr.mean()) / np.sqrt(hr.var() / len(hr) + allr.var() / len(allr)) if len(hr) > 2 else np.nan
        draws = np.array([allr.values[rng.choice(len(allr), len(hr), replace=False)].mean() for _ in range(10000)]) if len(hr) else np.array([np.nan])
        on_orig = tr[tr.overnight].orig.sum()
        on_ts = tr[tr.overnight].topstep.sum()
        row = {"market": sym, "order": order, "tf": s["timeframe"], "settings": s,
               "orig": summary(tr, days, "orig"), "topstep": summary(tr, days, "topstep"), "intraday": summary(itr, days, "intraday"),
               "trades": int(len(tr)), "overnight_trades": int(tr.overnight.sum()), "nights_held": len(hr),
               "overnight_stops": int(tr.overnight_stop.sum()),
               "overnight_profit_kept": round(on_ts / on_orig, 2) if on_orig > 0 else None,
               "overnight_pnl_micro": {"orig": round(on_orig / 10), "topstep": round(on_ts / 10)},
               "held_night_bp": round(1e4 * hr.mean(), 2) if len(hr) else None, "all_night_bp": round(1e4 * allr.mean(), 2),
               "welch_t": round(float(welch), 2), "beat_random_nights": round(float((draws < hr.mean()).mean()), 3) if len(hr) else None}
        res.append(row)
        o, t, i = row["orig"], row["topstep"], row["intraday"]
        print(f"{sym} {s['timeframe']} #{order}: dev {o['dev']['sharpe']}/{t['dev']['sharpe']}/{i['dev']['sharpe']}  "
              f"val {o['val']['sharpe']}/{t['val']['sharpe']}/{i['val']['sharpe']}  (orig/topstep/intraday)  "
              f"on-trades {row['overnight_trades']}/{row['trades']} kept {row['overnight_profit_kept']}  "
              f"held {row['held_night_bp']}bp vs all {row['all_night_bp']}bp t {row['welch_t']} rand {row['beat_random_nights']}", flush=True)
    # plain overnight long per market (18:00 buy, 09:30 sell, every night), per micro, research-cost scale
    plain = {}
    for sym, (md, sessions, eth, nt, ngt, ngt_ret) in cache.items():
        spec = CONTRACT_SPECS[sym]
        cost = 2 * spec.tick_size * spec.multiplier + 2 * load_execution_config(load_funnel_config(ROOT / "configs/funnel/mr_funnel_es_v6_1h.yaml")).commission_per_contract
        pn = ngt * spec.multiplier - cost
        r = {}
        for w, (a, b) in WIN.items():
            x = pn[[d for d in pn.index if a <= d <= b]]
            r[w] = {"sharpe_per_night": round(float(x.mean() / x.std() * np.sqrt(252)), 2), "per_yr_micro": round(float(x.mean() * 252 / 10)),
                    "pf": round(float(x[x > 0].sum() / -x[x < 0].sum()), 2), "gross_bp": round(1e4 * float(ngt_ret[x.index].mean()), 2),
                    "t_gross": round(float(ngt_ret[x.index].mean() / ngt_ret[x.index].std() * np.sqrt(len(x))), 2)}
        plain[sym] = r
        print("plain overnight", sym, r, flush=True)
    Path(out).write_text(json.dumps({"picks": res, "plain_overnight": plain}, indent=1, default=str))


if __name__ == "__main__":
    main(sys.argv[1])
