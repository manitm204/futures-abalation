"""Quick ES test of the top-500 SPY RSI-divergence (v3, 15min) configs.

Configs: the 500 best development-Sharpe 15-minute rsi_v3 configs that passed stage 5 on SPY
(selection used SPY 2018-2022 only). ES 1-minute RTH bars 2018 .. 2024-12-31 are aggregated to 15 minutes;
2025+ bars are never loaded. Futures conventions: long only, 1 ES contract ($50/pt, tick 0.25),
$2.50/side commission, 1 tick adverse slippage on every fill, entry must fill in the signal's own
session, flat by the 16:00 ET close (the last 15-minute bar's close).

Usage: PYTHONPATH=. .venv/bin/python scripts/run_rsi_es_quick.py
"""

from __future__ import annotations

import glob
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import polars as pl

from src.strategies.rsi_divergence.backtest import BREAKOUT_BARS, RSIData, as_params, signal_arrays
from src.strategies.rsi_divergence.config import RSIDivergenceV3Config

ROOT = Path(__file__).resolve().parents[1]
CLEAN = ROOT.parent / "mean-reversion-backtest/data/clean"
SPECS = {  # symbol: (multiplier $/pt, tick, day-session open minute-of-hour offset for 15m bars)
    "ES": (50.0, 0.25, 0), "NQ": (20.0, 0.25, 0), "RTY": (50.0, 0.10, 0),
    "GC": (100.0, 0.10, 5), "CL": (1000.0, 0.01, 0), "6E": (125_000.0, 0.00005, 5),
}
SYMBOL = sys.argv[1] if len(sys.argv) > 1 else "ES"
MULT, TICK, _OFF = SPECS[SYMBOL]
COMM = 2.50
N_CONFIGS = 500
DEV_END, VAL_END = np.datetime64("2022-12-31"), np.datetime64("2024-12-31")
OUT = ROOT / "runs/rsi_quick"


def load_bars_15m(symbol: str) -> pl.DataFrame:
    files = []
    for y in range(2018, 2025):  # holdout years are never read
        files += glob.glob(str(CLEAN / f"symbol={symbol}/timeframe=1min/year={y}/**/*.parquet"), recursive=True)
    df = pl.read_parquet(sorted(files)).filter(pl.col("is_regular_session")).sort("bar_open_ts")
    df = df.filter(pl.col("session_date_ny") <= pl.date(2024, 12, 31))
    g = (df.group_by_dynamic("bar_open_ts_ny", every="15m", offset=f"{_OFF}m", group_by="session_date_ny", closed="left", label="left")
           .agg(pl.col("bar_open_ts").first(), pl.col("open").first(), pl.col("high").max(),
                pl.col("low").min(), pl.col("close").last(), pl.col("volume").sum()))
    # a 15-minute bar needs all its minutes? keep partial bars only if the session is a half day; drop none (RTH only).
    return g.sort("bar_open_ts").select(["bar_open_ts", "session_date_ny", "open", "high", "low", "close", "volume"])


def simulate(data: RSIData, cfg: RSIDivergenceV3Config, last_idx_of_day: np.ndarray):
    p = as_params(cfg)
    sig_c, _, _ = signal_arrays(data, p)
    o, hi, lo, c, n = data.open, data.high, data.low, data.close, data.n
    atr, sd = data.atr, data.session_date
    allowed = data.entry_allowed(p.session_window)
    H = p.max_hold
    out = []  # (exit_day, pnl_dollars, entry_idx, exit_idx, reason)
    next_ok = 0
    for ci in sig_c:
        ci = int(ci)
        if ci < next_ok:
            continue
        trig = ci
        if p.entry_breakout:
            hit_b = np.flatnonzero(c[ci + 1:min(ci + 1 + BREAKOUT_BARS, n)] > hi[ci])
            if not len(hit_b):
                continue
            trig = ci + 1 + int(hit_b[0])
        e = trig + 1
        if e >= n or sd[e] != sd[ci] or not allowed[e]:
            continue  # entry must fill in the signal's own session
        a = atr[e - 1]
        if not math.isfinite(a) or a <= 0:
            continue
        risk = p.stop_atr * a
        raw = o[e]
        stop, target = raw - risk, raw + p.target_r * risk
        entry_px = raw + TICK
        L = int(last_idx_of_day[e])
        last_scan = min(e + H - 1, L)
        seg_lo, seg_hi = lo[e:last_scan + 1], hi[e:last_scan + 1]
        hit = np.flatnonzero((seg_lo <= stop) | (seg_hi >= target))
        if len(hit):
            j = e + int(hit[0])
            if lo[j] <= stop:
                exit_px, why, x = min(o[j], stop) - TICK, "stop", j
            else:
                exit_px, why, x = target - TICK, "target", j
        elif e + H <= L:
            x, why = e + H, "time"
            exit_px = o[x] - TICK
        else:
            x, why = L, "close"
            exit_px = c[L] - TICK
        pnl = (exit_px - entry_px) * MULT - 2 * COMM
        out.append((sd[x], pnl, e, x, why))
        next_ok = x
    return out


def metrics(trades, days):
    pnl = np.array([t[1] for t in trades]) if trades else np.array([])
    n = len(pnl)
    if n == 0:
        return dict(n=0, net=0.0, pf=float("nan"), sharpe=float("nan"), years_pos=0)
    daily = {}
    for d, p, *_ in trades:
        daily[d] = daily.get(d, 0.0) + p
    series = np.array([daily.get(d, 0.0) for d in days])
    sd = series.std(ddof=1) if len(series) > 1 else 0.0
    sharpe = series.mean() / sd * math.sqrt(252) if sd > 0 else float("nan")
    gp, gl = pnl[pnl > 0].sum(), -pnl[pnl < 0].sum()
    yrs = {}
    for d, p, *_ in trades:
        yrs[str(d)[:4]] = yrs.get(str(d)[:4], 0.0) + p
    return dict(n=n, net=float(pnl.sum()), pf=float(gp / gl) if gl > 0 else float("inf"),
                sharpe=float(sharpe), years_pos=sum(v > 0 for v in yrs.values()), n_years=len(yrs))


def main() -> None:
    t0 = time.time()
    cs = pl.read_parquet(ROOT / "runs/funnel/rsi_v3/config_status.parquet")
    pick = (cs.filter((pl.col("timeframe") == "15min") & (pl.col("s5_status") == "pass"))
              .sort("dev_sharpe", descending=True).head(N_CONFIGS))
    print(f"{pick.height} configs; SPY dev Sharpe {pick['dev_sharpe'].min():.2f}..{pick['dev_sharpe'].max():.2f}", flush=True)
    bars = load_bars_15m(SYMBOL)
    data = RSIData(bars)
    print(f"{SYMBOL} 15m bars {data.n:,} {data.days[0]}..{data.days[-1]} loaded in {time.time()-t0:.0f}s", flush=True)
    last_idx = np.empty(data.n, dtype=np.int64)
    prev = 0
    for end in data.day_end_idx:
        last_idx[prev:end + 1] = end
        prev = end + 1
    dev_days = data.days[data.days <= DEV_END]
    val_days = data.days[(data.days > DEV_END) & (data.days <= VAL_END)]

    rows = []
    for r in pick.iter_rows(named=True):
        cfg = RSIDivergenceV3Config(
            symbol=SYMBOL, timeframe="15min", rsi_lookback=r["rsi_lookback"], pivot_left=r["pivot_left"],
            pivot_right=r["pivot_right"], max_pivot_gap=r["max_pivot_gap"], min_rsi_diff=r["min_rsi_diff"],
            stop_atr=r["stop_atr"], target_r=r["target_r"], max_hold=r["max_hold"], rsi_extreme=r["rsi_extreme"],
            adx_filter=r["adx_filter"], min_price_div_atr=r["min_price_div_atr"], trend_filter=r["trend_filter"],
            entry_confirmation=r["entry_confirmation"], session_window=r["session_window"])
        tr = simulate(data, cfg, last_idx)
        dev = metrics([t for t in tr if t[0] <= DEV_END], dev_days)
        val = metrics([t for t in tr if DEV_END < t[0] <= VAL_END], val_days)
        rows.append({**{k: r[k] for k in ("config_id", "rsi_lookback", "pivot_left", "max_pivot_gap", "min_rsi_diff",
                                          "stop_atr", "target_r", "max_hold", "rsi_extreme", "min_price_div_atr",
                                          "trend_filter", "entry_confirmation", "session_window")},
                     "spy_dev_sharpe": r["dev_sharpe"], "spy_dev_return": r["dev_net_return"],
                     **{f"dev_{k}": v for k, v in dev.items()}, **{f"val_{k}": v for k, v in val.items()}})
    OUT.mkdir(parents=True, exist_ok=True)
    df = pl.DataFrame(rows)
    df.write_csv(OUT / f"{SYMBOL}_quick_results.csv")
    print(f"done {len(rows)} configs in {time.time()-t0:.0f}s -> {OUT/(SYMBOL+'_quick_results.csv')}", flush=True)


if __name__ == "__main__":
    sys.exit(main())
