"""HOLDOUT (2025-01-01 ..) run of the quick RSI-divergence futures test. Every market access is ledgered.

Runs (a) the 9 frozen picks (top 3 per ES/NQ/RTY by min(dev,val) Sharpe), (b) all 500 configs on all six
markets, (c) a long-only open-to-close 1-contract benchmark. History from 2018 is loaded so indicators warm up;
metrics are scored on holdout exits only.  Usage: PYTHONPATH=. .venv/bin/python scripts/run_rsi_holdout.py
"""
import glob, importlib, json, math, sys
from pathlib import Path
import numpy as np, polars as pl
sys.path.insert(0, "scripts")
import run_rsi_quick as q
from src.experiments.data_access import append_ledger, DEFAULT_LEDGER

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "runs/rsi_quick"
HO = np.datetime64("2025-01-01")
MARKETS = ["ES", "NQ", "RTY", "GC", "CL", "6E"]

def load_all(symbol):
    files = sorted(glob.glob(str(q.CLEAN / f"symbol={symbol}/timeframe=1min/year=*/**/*.parquet"), recursive=True))
    df = pl.read_parquet(files).filter(pl.col("is_regular_session")).sort("bar_open_ts")
    off = q.SPECS[symbol][2]
    g = (df.group_by_dynamic("bar_open_ts_ny", every="15m", offset=f"{off}m", group_by="session_date_ny", closed="left", label="left")
           .agg(pl.col("bar_open_ts").first(), pl.col("open").first(), pl.col("high").max(), pl.col("low").min(),
                pl.col("close").last(), pl.col("volume").sum()))
    return g.sort("bar_open_ts").select(["bar_open_ts", "session_date_ny", "open", "high", "low", "close", "volume"]), df

def cfg_from(r, m):
    return q.RSIDivergenceV3Config(symbol=m, timeframe="15min", rsi_lookback=r["rsi_lookback"], pivot_left=r["pivot_left"],
        pivot_right=1, max_pivot_gap=r["max_pivot_gap"], min_rsi_diff=r["min_rsi_diff"], stop_atr=r["stop_atr"],
        target_r=r["target_r"], max_hold=r["max_hold"], rsi_extreme=r["rsi_extreme"], adx_filter="off",
        min_price_div_atr=r["min_price_div_atr"], trend_filter=r["trend_filter"],
        entry_confirmation=r["entry_confirmation"], session_window=r["session_window"])

def picks_for(m):
    d = pl.read_csv(OUT / f"{m}_quick_results.csv")
    d = d.filter((pl.col("dev_n") >= 100) & (pl.col("val_n") >= 40) & (pl.col("dev_net") > 0) & (pl.col("val_net") > 0))
    d = d.with_columns(pl.min_horizontal("dev_sharpe", "val_sharpe").alias("k")).sort("k", descending=True)
    d = d.unique(subset=["dev_n", "dev_net", "val_n", "val_net"], keep="first", maintain_order=True)
    seen, out = set(), []
    for r in d.iter_rows(named=True):
        k = (r["rsi_lookback"], r["pivot_left"], r["max_pivot_gap"])
        if k in seen: continue
        seen.add(k); out.append(r)
        if len(out) == 3: break
    return [r["config_id"] for r in out]

def main():
    allres, bench = {}, {}
    for m in MARKETS:
        bars, raw = load_all(m)
        last = raw["session_date_ny"].max()
        append_ledger({"symbol": m, "phase": "holdout", "command": "rsi_quick_holdout", "experiment_id": "rsi_quick_v1",
                       "actual_last_session": str(last), "rows": raw.height, "note": "500 SPY-derived configs + 9 frozen picks, 15m, 1 contract"},
                      DEFAULT_LEDGER)
        q.SYMBOL = m; q.MULT, q.TICK, _ = q.SPECS[m]
        data = q.RSIData(bars)
        L = np.empty(data.n, dtype=np.int64); p = 0
        for e in data.day_end_idx: L[p:e + 1] = e; p = e + 1
        ho_days = data.days[data.days >= HO]
        # benchmark: long 1 contract open of first bar -> close of last bar of each session (1 tick slip each side, $2.5/side)
        first = np.concatenate([[0], data.day_end_idx[:-1] + 1])
        bpnl = (data.close[data.day_end_idx] - q.TICK - (data.open[first] + q.TICK)) * q.MULT - 2 * q.COMM
        bd = {str(d): v for d, v in zip(data.days, bpnl)}
        bench[m] = {k: float(sum(v for d, v in bd.items() if lo <= d <= hi)) for k, (lo, hi) in
                    {"dev": ("2018-01-01", "2022-12-31"), "val": ("2023-01-01", "2024-12-31"), "holdout": ("2025-01-01", "2099")}.items()}
        sd = np.array([bd[str(d)] for d in ho_days]); bench[m]["holdout_sharpe"] = float(sd.mean() / sd.std(ddof=1) * math.sqrt(252))
        cs = pl.read_csv(OUT / f"{m}_quick_results.csv")
        base = pl.read_parquet(ROOT / "runs/funnel/rsi_v3/config_status.parquet").select("config_id", "pivot_right")  # all 1
        rows = []
        for r in cs.iter_rows(named=True):
            tr = q.simulate(data, cfg_from(r, m), L)
            h = q.metrics([t for t in tr if t[0] >= HO], ho_days)
            rows.append({"config_id": r["config_id"], **{f"ho_{k}": v for k, v in h.items()},
                         "dev_sharpe": r["dev_sharpe"], "val_sharpe": r["val_sharpe"], "dev_net": r["dev_net"], "val_net": r["val_net"], "val_n": r["val_n"], "dev_n": r["dev_n"]})
        df = pl.DataFrame(rows); df.write_csv(OUT / f"{m}_holdout_results.csv")
        print(m, "holdout", ho_days[0], "..", ho_days[-1], len(ho_days), "days; configs", df.height, flush=True)
        allres[m] = df
    json.dump(bench, open(OUT / "holdout_benchmark.json", "w"), indent=1)

if __name__ == "__main__":
    main()
