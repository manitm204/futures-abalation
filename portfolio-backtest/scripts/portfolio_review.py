"""Portfolio review of the kept strategies on ONE MICRO each, 2018 to Oct 2026.

Input: runs/portfolio/review_v1/trades/*.parquet from extract_pick_trades.py / rsi_extract_trades.py.
Library functions used by the analysis notebook-style runs below (import or run as a script).
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1] / "runs" / "portfolio" / "review_v1"
TR = ROOT / "trades"
BAR_MIN = {"1min": 1, "5min": 5, "15min": 15}

# name -> (file stem, market, family, live-bot id or "")
CANDS = {
    "NQ open-sweep #64":    ("os_nq_64", "NQ", "open sweep", "S2"),
    "GC open-sweep #7":     ("os_gc_7", "GC", "open sweep", ""),
    "NQ noise-band #1":     ("nb_nq_1_ext", "NQ", "noise band", "S6"),
    "ES noise-band #3":     ("nb_es_3", "ES", "noise band", ""),
    "ES BB-KC #271":        ("bbkc_es_271", "ES", "BB-KC squeeze", "S7"),
    "ES BB-KC #14":         ("bbkc_es_14_min", "ES", "BB-KC squeeze", ""),
    "NQ BB-KC #77":         ("bbkc_nq_77", "NQ", "BB-KC squeeze", ""),
    "NQ NR-N #2":           ("nr_nq_2", "NQ", "NR-N squeeze", ""),
    "NQ month-end #77":     ("me_nq_77", "NQ", "month end", ""),
    "RTY month-end #51":    ("me_rty_51", "RTY", "month end", "S4"),
    "ES convexity #7":      ("pc_es_7", "ES", "convexity", ""),
    "ES RSI div":           ("rsi_es", "ES", "RSI divergence", ""),
    "RTY RSI div":          ("rsi_rty", "RTY", "RSI divergence", ""),
}
PERIODS = {"dev": ("2018-01-01", "2022-12-31"), "val": ("2023-01-01", "2024-12-31"), "hold": ("2025-01-01", "2026-12-31"),
           "all": ("2018-01-01", "2026-12-31")}


def load_trades() -> dict[str, pd.DataFrame]:
    out = {}
    for name, (stem, mkt, fam, bot) in CANDS.items():
        f = TR / f"{stem}.parquet"
        if not f.exists():
            continue
        meta = json.loads(f.with_suffix(".json").read_text())
        df = pd.read_parquet(f)
        df["session"] = pd.to_datetime(df["session"]).dt.normalize()
        bm = BAR_MIN.get(meta.get("timeframe", "1min"), 1)
        df["entry_ts"] = pd.to_datetime(df["entry_ts"])
        df["exit_end"] = pd.to_datetime(df["exit_ts"]) + pd.Timedelta(minutes=bm)
        df["strategy"], df["market"] = name, mkt
        out[name] = df
    return out


def calendar(trades: dict[str, pd.DataFrame]) -> pd.DatetimeIndex:
    """Common trading days: NYSE days present in every equity strategy's session list, up to the
    earliest last session across strategies."""
    sess = None
    end = None
    for name, (stem, *_rest) in CANDS.items():
        f = TR / f"{stem}.json"
        if not f.exists():
            continue
        m = json.loads(f.read_text())
        s = set(m["sessions"])
        e = pd.Timestamp(m["last_session"])
        end = e if end is None else min(end, e)
        if m["symbol"] in ("ES", "NQ", "RTY"):
            sess = s if sess is None else sess & s
    idx = pd.DatetimeIndex(sorted(pd.Timestamp(x) for x in sess))
    return idx[(idx >= "2018-01-01") & (idx <= end)]


def daily(df: pd.DataFrame, days: pd.DatetimeIndex, col: str = "pnl_micro") -> pd.Series:
    s = df.groupby("session")[col].sum()
    return s.reindex(days, fill_value=0.0)


def stats(d: pd.Series, n_trades: int | None = None) -> dict:
    if len(d) == 0:
        return {}
    eq = d.cumsum()
    dd = (eq - np.maximum.accumulate(np.r_[0.0, eq.values])[1:]).min()
    yrs = len(d) / 252
    sd = d.std(ddof=1)
    gp, gl = d[d > 0].sum(), -d[d < 0].sum()
    return {"net": d.sum(), "per_year": d.sum() / yrs, "sharpe": d.mean() / sd * np.sqrt(252) if sd > 0 else np.nan,
            "max_dd": dd, "calmar": (d.sum() / yrs) / -dd if dd < 0 else np.nan, "pf_daily": gp / gl if gl > 0 else np.nan,
            "worst_day": d.min(), "best_day": d.max(), "trades": n_trades}


def apply_book(trades: list[pd.DataFrame], sizes: dict[str, int], rule: str) -> pd.DataFrame:
    """Walk all trades in entry order and skip the ones the book rule forbids.
    rule "none": take everything.
    rule "same_side": a trade is skipped if an open trade on the same market is the other side, or an
        open ES trade and an NQ/RTY trade would be opposite sides (Topstep's correlated-hedge rule).
        GC is independent of the index futures.
    rule "bot": the current bot (one open trade per market, at most two open in total, same side except NQ/RTY).
    """
    allt = pd.concat(trades, ignore_index=True).sort_values(["entry_ts", "strategy"]).reset_index(drop=True)
    keep = np.zeros(len(allt), bool)
    open_: list[tuple] = []  # (exit_end, market, side)
    eq_idx = {"ES", "NQ", "RTY"}
    for i, r in enumerate(allt.itertuples(index=False)):
        open_ = [o for o in open_ if o[0] > r.entry_ts]
        ok = True
        if rule != "none":
            for (_x, m, s) in open_:
                if rule == "bot" and m == r.market:
                    ok = False
                if m == r.market and s != r.side:
                    ok = False
                if s != r.side and m != r.market and m in eq_idx and r.market in eq_idx and {m, r.market} != {"NQ", "RTY"}:
                    ok = False
            if rule == "bot" and len(open_) >= 2:
                ok = False
        if ok:
            keep[i] = True
            open_.append((r.exit_end, r.market, r.side))
    out = allt[keep].copy()
    out["pnl"] = out["pnl_micro"] * out["strategy"].map(sizes).fillna(0)
    return out


def combine_sim(d: pd.Series, target: float, mll: float, trailing: bool, buffer: float = 0.0) -> dict:
    """Start a combine on every day; run until the profit target or the max-loss floor is reached.
    Trailing: floor = peak end-of-day balance - mll, capped at the start balance (Topstep locks it there).
    Daily closes only (an intraday dip below the floor is not seen), so `buffer` tightens the floor."""
    v = d.values
    n = len(v)
    res = []
    for s in range(n):
        bal, peak = 0.0, 0.0
        out = None
        for k in range(s, n):
            bal += v[k]
            if trailing:
                peak = max(peak, bal)
            floor = min(peak - mll, 0.0) + buffer if trailing else -mll + buffer
            if bal <= floor:
                out = ("fail", k - s + 1)
                break
            if bal >= target:
                out = ("pass", k - s + 1)
                break
        if out is None:
            out = ("open", n - s)
        res.append(out)
    done = [r for r in res if r[0] != "open"]
    p = [r for r in done if r[0] == "pass"]
    return {"pass_rate": len(p) / len(done) if done else np.nan, "n_starts": len(done),
            "median_days_to_pass": float(np.median([r[1] for r in p])) if p else np.nan,
            "median_days_to_fail": float(np.median([r[1] for r in done if r[0] == "fail"])) if len(p) < len(done) else np.nan}
