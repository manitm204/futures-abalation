"""Picks under Topstep hours (trade 18:00-16:10 ET, flat 16:10-18:00), dev / val / holdout.

Run from inside the pick's project (imports that project's simulator):
  cd mean-reversion-backtest && PYTHONPATH=. .venv/bin/python ../portfolio-backtest/scripts/topstep_24h.py mr OUT.json
  cd bbkc-squeeze-backtest  && PYTHONPATH=. .venv/bin/python ../portfolio-backtest/scripts/topstep_24h.py cb OUT.json [run_id:order ...]

Modes (P&L per ONE full contract, research costs: commission + 1 tick/side; micro $ = /10):
  rth          as researched (day-session bars; MR may hold overnight)
  rth_reentry  MR only: every overnight hold sold at 16:09, bought back at the 18:00 open (+1 round trip),
               stop live on the 1-minute Globex bars overnight
  h24_flat     the same settings on 18:00-16:10 bars (the Topstep trading day): signals any time, flat at
               the 16:09 close, nothing held through the break
  h24_reentry  MR only: 18:00-16:10 bars, holds may continue across days; each break crossed costs the
               16:09 -> 18:00 move and one extra round trip

Bars: the clean 1-minute Globex bars, session_date_ny = the CME trading day (18:00 starts the next day),
16:10-17:59 dropped, aggregated to the pick's timeframe aligned to 18:00. The holdout is read through
authorize_holdout_access (command topstep_24h_check) and ledgered.
"""
from __future__ import annotations

import hashlib
import json
import sys
from datetime import date, time
from pathlib import Path

import numpy as np
import pandas as pd
import polars as pl

from src.experiments.data_access import authorize_holdout_access, load_phase_bars
from src.experiments.funnel_config import load_execution_config, load_funnel_config

PH = {"dev": (date(2018, 1, 1), date(2022, 12, 31)), "val": (date(2023, 1, 1), date(2024, 12, 31)),
      "hold": (date(2025, 1, 1), date(2026, 12, 31))}
MR_PICKS = [("ES", "es_v6_1h", "ES/portfolio_v6_1h_holdout", 8), ("ES", "es_v6_1h", "ES/portfolio_v6_1h_holdout", 15),
            ("NQ", "nq_v7_15m", "NQ/portfolio_v7_holdout", 119), ("NQ", "nq_v7_15m", "NQ/portfolio_v7_holdout", 1),
            ("YM", "ym_v7_15m", "YM/portfolio_v7_holdout", 51), ("YM", "ym_v7_15m", "YM/portfolio_v7_holdout", 9),
            ("RTY", "rty_v7_15m", "RTY/portfolio_v7_holdout", 141), ("RTY", "rty_v7_15m", "RTY/portfolio_v7_holdout", 47),
            ("GC", "gc_v6_15m", "GC/portfolio_v6_holdout", 15), ("GC", "gc_v6_15m", "GC/portfolio_v6_holdout", 17),
            ("CL", "cl_v7", "CL/portfolio_v7_holdout", 87), ("CL", "cl_v7", "CL/portfolio_v7_holdout", 73)]


def topstep_bars(m1: pl.DataFrame, tf: str) -> pl.DataFrame:
    """18:00-16:10 ET bars per CME trading day, buckets aligned to 18:00 (15m / 1h / 5m all divide it)."""
    minutes = {"1min": 1, "5min": 5, "15min": 15, "1h": 60, "60min": 60}[tf]
    t = pl.col("bar_open_ts_ny").dt.time()
    src = m1.filter((t < time(16, 10)) | (t >= time(18, 0))).sort("bar_open_ts")
    extra = ["price_adjustment"] if "price_adjustment" in src.columns else []
    g = (src.with_columns(pl.col("bar_open_ts").dt.truncate(f"{minutes}m").alias("b"))
         .group_by(["session_date_ny", "b"], maintain_order=True)
         .agg(pl.col("open").first(), pl.col("high").max(), pl.col("low").min(), pl.col("close").last(),
              pl.col("volume").sum(), *[pl.col(c).last() for c in extra], pl.col("symbol").first(),
              pl.col("bar_open_ts_ny").first(), pl.col("is_regular_session").first()))
    return g.rename({"b": "bar_open_ts"}).with_columns(pl.col("bar_open_ts_ny").dt.truncate(f"{minutes}m")).sort("bar_open_ts")


def per_phase(tr: pd.DataFrame, cal: dict) -> dict:
    out = {}
    for ph, (a, b) in PH.items():
        days = cal[ph]
        t = tr[(tr.day >= a) & (tr.day <= b)]
        p = t.groupby("day").pnl.sum().reindex(days, fill_value=0.0)
        if not len(days):
            continue
        eq = p.cumsum()
        g, l = t.pnl[t.pnl > 0].sum(), -t.pnl[t.pnl < 0].sum()
        r = {"sharpe": round(float(p.mean() / p.std() * np.sqrt(252)), 2) if p.std() > 0 else None,
             "pf": round(float(g / l), 2) if l > 0 else None, "trades": int(len(t)),
             "net_micro": int(round(t.pnl.sum() / 10)), "maxdd_micro": int(round(float((eq - eq.cummax()).min()) / 10))}
        if ph == "hold":
            r["years"] = {}
            for y in (2025, 2026):
                py = p[[d for d in days if d.year == y]]
                ty = t[t.day.map(lambda d: d.year) == y]
                gy, ly = ty.pnl[ty.pnl > 0].sum(), -ty.pnl[ty.pnl < 0].sum()
                eqy = py.cumsum()
                r["years"][y] = {"sharpe": round(float(py.mean() / py.std() * np.sqrt(252)), 2) if py.std() > 0 else None,
                                 "pf": round(float(gy / ly), 2) if ly > 0 else None, "trades": int(len(ty)),
                                 "net_micro": int(round(ty.pnl.sum() / 10)), "maxdd_micro": int(round(float((eqy - eqy.cummax()).min()) / 10))}
        out[ph] = r
    return out


def calendar(data) -> dict:
    days = [pd.Timestamp(x).date() for x in data.days]
    return {ph: [d for d in days if a <= d <= b] for ph, (a, b) in PH.items()}


def trades_of(sim, data, mult, comm) -> pd.DataFrame:
    sd = data.session_date.astype("datetime64[D]")
    q = np.asarray(sim.quantity, float)
    side = np.asarray(getattr(sim, "side", np.ones(len(q))), float)
    pnl = side * (np.asarray(sim.exit_px) - np.asarray(sim.entry_px)) * mult - 2 * comm
    ei, xi = np.asarray(sim.entry_idx, int), np.asarray(sim.exit_idx, int)
    return pd.DataFrame({"ei": ei, "xi": xi, "pnl": pnl, "side": side,
                         "eday": [pd.Timestamp(sd[i]).date() for i in ei], "day": [pd.Timestamp(sd[i]).date() for i in xi]})


def reentry_adjust(tr: pd.DataFrame, data, sim, eth, mult, tick, comm, check_stop: bool) -> pd.DataFrame:
    """Overnight holds: remove each 16:09-close -> 18:00-open move, add a round trip; optional overnight stop."""
    ts, eo, elo, ecl, esd = eth
    sd = data.session_date.astype("datetime64[D]")
    stops = np.asarray(sim.stop_level, float)
    out = tr.copy()
    out["nrt"] = 1
    out["stop_night"] = False
    out["stop_ts_ny"] = pd.NaT
    rt = 2 * tick * mult + 2 * comm
    for k in np.flatnonzero((tr.eday != tr.day).values):
        ei, xi = int(tr.ei.iat[k]), int(tr.xi.iat[k])
        d0, d1 = sd[ei], sd[xi]
        # trading days crossed: each boundary between consecutive trading days in [d0, d1]
        i_a = np.searchsorted(esd, d0, "left")
        i_b = np.searchsorted(esd, d1, "right")
        days_k = np.unique(esd[i_a:i_b])
        adj, extra, stopped = 0.0, 0.0, None
        for j in range(len(days_k) - 1):
            a = np.searchsorted(esd, days_k[j], "right") - 1        # last bar of day j (16:09)
            b = a + 1                                               # first bar of day j+1 (18:00)
            adj -= (eo[b] - ecl[a]); extra += rt
            if check_stop and np.isfinite(stops[k]):
                e = np.searchsorted(ts, np.datetime64(pd.Timestamp(days_k[j + 1]).date()) + np.timedelta64(570, "m"))
                hit = np.flatnonzero(elo[b:e] <= stops[k])
                if len(hit):
                    jj = b + hit[0]
                    stopped = min(eo[jj], stops[k]) - tick
                    out.iat[k, out.columns.get_loc("stop_ts_ny")] = pd.Timestamp(ts[jj])
                    break
        out.iat[k, out.columns.get_loc("nrt")] = 1 + int(round(extra / rt))
        out.iat[k, out.columns.get_loc("stop_night")] = stopped is not None
        if stopped is not None:
            out.iat[k, out.columns.get_loc("pnl")] = (stopped - float(sim.entry_px[k])) * mult + adj * mult - 2 * comm - extra
        else:
            out.iat[k, out.columns.get_loc("pnl")] = tr.pnl.iat[k] + adj * mult - extra
    return out


def load_all(fcfg, sym, manifest_sha):
    auth = authorize_holdout_access(manifest_sha256=manifest_sha, confirm=True, command="topstep_24h_check")
    bars, _ = load_phase_bars(fcfg, sym, "holdout", command="topstep_24h_check", authorization=auth,
                              experiment_id="Topstep hours check: RTH vs 18:00-16:10 bars, dev/val/holdout")
    m = bars.sort("bar_open_ts")
    t = m["bar_open_ts_ny"].dt.time()
    keep = m.filter((t < time(16, 10)) | (t >= time(18, 0)))
    eth = (keep["bar_open_ts_ny"].dt.replace_time_zone(None).to_numpy(), keep["open"].to_numpy(), keep["low"].to_numpy(),
           keep["close"].to_numpy(), keep["session_date_ny"].to_numpy().astype("datetime64[D]"))
    return bars, eth


def run_mr(out: str) -> None:
    from src.data.aggregation import aggregate_bars
    from src.data.futures import CONTRACT_SPECS
    from src.strategies.mean_reversion.backtest import MRData, MRParams, simulate_mean_reversion
    FD = Path("..").resolve() / "futures-results" / "data"
    res, cache = [], {}
    for sym, cfgname, src, order in MR_PICKS:
        fcfg = load_funnel_config(Path(f"configs/funnel/mr_funnel_{cfgname}.yaml"))
        ec = load_execution_config(fcfg)
        spec = CONTRACT_SPECS[sym]
        mult, tick, comm = spec.multiplier, spec.tick_size, ec.commission_per_contract
        if sym not in cache:
            sha = Path(f"runs/funnel/mr_{cfgname}/selection_manifest.sha256").read_text().strip()
            bars, eth = load_all(fcfg, sym, sha)
            cache[sym] = {"eth": eth, "rth": {}, "h24": {}}
            for tf in ("15min", "1h"):
                cache[sym]["rth"][tf] = MRData(aggregate_bars(bars, timeframe=tf))
                cache[sym]["h24"][tf] = MRData(topstep_bars(bars, tf))
        leg = next(l for l in json.load(open(FD / f"{src}.json"))["legs"] if l["order"] == order)
        s = leg["settings"]
        sl = s["stop_atr_multiple"]
        p = MRParams(sym, s["timeframe"], s["mean_type"], int(s["mean_lookback"]), int(s["std_lookback"]),
                     float(s["entry_z"]), float(s["exit_z"]), int(s["max_holding_bars"]), "none",
                     s["entry_confirmation"], 0, None if sl in ("none", None) else float(sl))
        C = cache[sym]
        row = {"market": sym, "tf": s["timeframe"], "order": order}
        d = C["rth"][s["timeframe"]]
        sim = simulate_mean_reversion(d, p, exec_config=ec, starting_equity=ec.starting_equity)
        tr = trades_of(sim, d, mult, comm)
        row["rth"] = per_phase(tr, calendar(d))
        row["rth_reentry"] = per_phase(reentry_adjust(tr, d, sim, C["eth"], mult, tick, comm, True), calendar(d))
        h = C["h24"][s["timeframe"]]
        simf = simulate_mean_reversion(h, p, exec_config=ec, starting_equity=ec.starting_equity, intraday_only=True)
        trf = trades_of(simf, h, mult, comm)
        row["h24_flat"] = per_phase(trf, calendar(h))
        hh = pd.Series([pd.Timestamp(x).hour for x in np.asarray(h.bar_open)[trf.ei.values].astype("datetime64[ns]")])
        row["h24_flat_entries_overnight_share"] = None  # filled below (NY time)
        ny = pd.DatetimeIndex(np.asarray(h.bar_open)[trf.ei.values]).tz_localize("UTC").tz_convert("America/New_York")
        on = (ny.time < time(9, 30)) | (ny.time >= time(18, 0))
        row["h24_flat_entries_overnight_share"] = round(float(on.mean()), 2) if len(on) else None
        sub = trf[on]
        row["h24_flat_overnight_entries_only"] = per_phase(sub, calendar(h))
        simr = simulate_mean_reversion(h, p, exec_config=ec, starting_equity=ec.starting_equity)
        trr = trades_of(simr, h, mult, comm)
        row["h24_reentry"] = per_phase(reentry_adjust(trr, h, simr, C["eth"], mult, tick, comm, False), calendar(h))
        res.append(row)
        f = lambda m: " ".join(f"{ph} {row[m][ph]['sharpe']}" for ph in ("dev", "val", "hold"))
        print(f"{sym} {s['timeframe']} #{order} | rth {f('rth')} | rth_reentry {f('rth_reentry')} | h24_flat {f('h24_flat')} | h24_reentry {f('h24_reentry')}", flush=True)
    Path(out).write_text(json.dumps(res, indent=1, default=str))


def run_cb(out: str, picks: list[str]) -> None:
    import scripts.run_cb_funnel as F
    from src.data.aggregation import aggregate_bars
    from src.data.futures import CONTRACT_SPECS
    from src.strategies.compression_breakout.backtest import CBData, simulate_compression_breakout
    res = []
    for pk in picks:
        run_id, order = pk.split(":")
        order = int(order)
        parts = run_id.split("_")
        base = Path("configs/funnel") / f"{parts[0]}_{parts[1]}_funnel_{'_'.join(parts[2:])}"
        cfg_path = base.with_name(base.name + ".as_frozen.yaml")
        cfg_path = cfg_path if cfg_path.exists() else base.with_name(base.name + ".yaml")
        fcfg = load_funnel_config(cfg_path)
        F._select_space(fcfg)
        ec = load_execution_config(fcfg)
        rr = Path("runs/funnel") / run_id
        cand = {c["dev_order"]: c for c in json.loads((rr / "frozen_representatives.json").read_text())["candidates"]}[order]
        p = F._params(cand["params"])
        sel = json.loads((rr / "selection_manifest.json").read_text())
        sym = fcfg.symbol
        spec = CONTRACT_SPECS[sym]
        mult, comm = spec.multiplier, ec.commission_per_contract
        bars, eth = load_all(fcfg, sym, F._sha(sel))
        tf = cand["params"].get("timeframe", "15min")
        row = {"run": run_id, "order": order, "market": sym, "tf": tf}
        d = CBData(aggregate_bars(bars, timeframe=tf))
        row["rth"] = per_phase(trades_of(simulate_compression_breakout(d, p, exec_config=ec, starting_equity=ec.starting_equity), d, mult, comm), calendar(d))
        h = CBData(topstep_bars(bars, tf))
        simh = simulate_compression_breakout(h, p, exec_config=ec, starting_equity=ec.starting_equity)
        trh = trades_of(simh, h, mult, comm)
        row["h24_flat"] = per_phase(trh, calendar(h))
        ny = pd.DatetimeIndex(np.asarray(h.bar_open)[trh.ei.values]).tz_localize("UTC").tz_convert("America/New_York")
        on = (ny.time < time(9, 30)) | (ny.time >= time(18, 0))
        row["h24_flat_entries_overnight_share"] = round(float(on.mean()), 2) if len(on) else None
        row["h24_flat_overnight_entries_only"] = per_phase(trh[on], calendar(h))
        row["h24_flat_rth_entries_only"] = per_phase(trh[~on], calendar(h))
        res.append(row)
        f = lambda m: " ".join(f"{ph} {row[m][ph]['sharpe']}" for ph in ("dev", "val", "hold"))
        print(f"{sym} {tf} {run_id}#{order} | rth {f('rth')} | h24_flat {f('h24_flat')} | overnight-entries {f('h24_flat_overnight_entries_only')} "
              f"(share {row['h24_flat_entries_overnight_share']})", flush=True)
    Path(out).write_text(json.dumps(res, indent=1, default=str))


if __name__ == "__main__":
    kind, out = sys.argv[1], sys.argv[2]
    if kind == "mr":
        run_mr(out)
    else:
        run_cb(out, sys.argv[3:])
