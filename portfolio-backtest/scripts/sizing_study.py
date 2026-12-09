"""Walk-forward sizing study for the 7-strategy book (portfolio review v1).

Every rule sets each strategy's micro count once a month from data strictly before that month.
The trade set is fixed first (same-side book rule on 1 micro each), so only the size changes.

Rules:
  equal       1 micro each (baseline)
  invvol      equal risk: micros_i = budget_i / sigma_i, budget_i = B / N
  sharpe      risk budget tilted by a shrunk Sharpe: budget_i  ~  max(S_i, 0) with
              S_i = w*S_expanding + (1-w)*S_prior, w = n_years/(n_years+K); capped at CAP share
  erc         equal risk contribution using the trailing covariance
All rules then scale the whole book to a target daily $ volatility (B) and round to whole micros
(min 1, so every strategy stays on). sigma_i = trailing LOOKBACK-day std of the strategy's daily
P&L on one micro (zeros on flat days included), which follows the contract's $ volatility as
prices change.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from portfolio_review import ROOT, apply_book, calendar, combine_sim, load_trades, stats

CORE = ["NQ open-sweep #64", "NQ noise-band #1", "NQ month-end #77", "ES BB-KC #271", "ES BB-KC #14",
        "RTY month-end #51", "GC open-sweep #7"]
LOOKBACK = 126
S_PRIOR, K, CAP = 0.5, 4.0, 0.35


def kept_daily(T, D, names) -> pd.DataFrame:
    t = apply_book([T[n] for n in names], {n: 1 for n in names}, "same_side")
    return t.pivot_table(index="session", columns="strategy", values="pnl", aggfunc="sum").reindex(D).fillna(0.0)[names]


def erc_weights(cov: np.ndarray, iters: int = 500) -> np.ndarray:
    n = len(cov)
    w = np.ones(n) / np.sqrt(np.diag(cov))
    for _ in range(iters):
        rc = w * (cov @ w)
        w *= (rc.mean() / rc) ** 0.5
    return w / w.sum()


def sizes_for(rule: str, hist: pd.DataFrame, target: float, min_micros: int = 1, max_micros: int = 20) -> pd.Series:
    rec = hist.iloc[-LOOKBACK:]
    sig = rec.std(ddof=1).clip(lower=1.0)
    n = len(sig)
    if rule == "equal":
        return pd.Series(1, index=hist.columns)
    if rule == "invvol":
        budget = pd.Series(1.0 / n, index=sig.index)
        raw = budget / sig
    elif rule == "sharpe":
        yrs = len(hist) / 252
        s_full = hist.mean() / hist.std(ddof=1) * np.sqrt(252)
        w = yrs / (yrs + K)
        s = (w * s_full + (1 - w) * S_PRIOR).clip(lower=0.0)
        b = s / s.sum()
        for _ in range(10):  # cap any one strategy's risk share, spread the excess
            over = b > CAP
            if not over.any():
                break
            ex = (b[over] - CAP).sum()
            b[over] = CAP
            b[~over] += ex * b[~over] / b[~over].sum()
        raw = b / sig
    elif rule == "erc":
        cov = rec.cov().values
        wts = erc_weights(cov)
        raw = pd.Series(wts, index=sig.index)
    else:
        raise ValueError(rule)
    # scale so the book's trailing daily vol (with the trailing covariance) hits the target
    cov = rec.cov().values
    vol = float(np.sqrt(raw.values @ cov @ raw.values))
    m = (raw * target / vol).round().clip(min_micros, max_micros).astype(int)
    return m


def run_rule(K_: pd.DataFrame, rule: str, target: float, start="2019-01-01", min_micros=1):
    days = K_.index
    months = pd.Series(days, index=days).groupby([days.year, days.month]).first()
    size_rows = {}
    for first in months[months >= pd.Timestamp(start)]:
        hist = K_[K_.index < first]
        size_rows[first] = sizes_for(rule, hist, target, min_micros=min_micros)
    S = pd.DataFrame(size_rows).T.reindex(days).ffill()
    S = S[S.index >= start]
    book = (K_.loc[S.index] * S).sum(axis=1)
    return book, S


def summarize(book: pd.Series, S: pd.DataFrame, label: str, haircut_book: pd.Series | None = None) -> dict:
    s = stats(book)
    eq = book.cumsum()
    dd = eq - eq.cummax()
    ep, inn = 0, False
    for v in dd.values:
        if v < -2000 and not inn:
            ep, inn = ep + 1, True
        if v == 0:
            inn = False
    a = combine_sim(book["2024":], 3000, 2000, True, 250)
    b = combine_sim(book["2024":], 4000, 2000, False, 250)
    r = {"rule": label, "avg micros": round(S.sum(axis=1).mean(), 1), "per_yr": round(s["per_year"]),
         "sharpe": round(s["sharpe"], 2), "hold_sh": round(stats(book["2025":])["sharpe"], 2), "maxdd": round(s["max_dd"]),
         "calmar": round(s["calmar"], 2), "dd>2k episodes": ep, "worst_day": round(s["worst_day"]),
         "std50K 2024+": f"{a['pass_rate']:.0%} ({a['median_days_to_pass']:.0f}d)",
         "static4k 2024+": f"{b['pass_rate']:.0%} ({b['median_days_to_pass']:.0f}d)"}
    if haircut_book is not None:
        h = combine_sim(haircut_book["2024":], 3000, 2000, True, 250)
        h2 = combine_sim(haircut_book["2024":], 4000, 2000, False, 250)
        r["half-edge std/static"] = f"{h['pass_rate']:.0%} / {h2['pass_rate']:.0%}"
    return r


def monthly_weights(K_: pd.DataFrame, rule: str, start="2019-01-01") -> dict:
    """Per month: (raw risk-weights / sigma vector, book vol of that vector) from data before the month."""
    days = K_.index
    months = pd.Series(days, index=days).groupby([days.year, days.month]).first()
    out = {}
    for first in months[months >= pd.Timestamp(start)]:
        hist = K_[K_.index < first]
        rec = hist.iloc[-LOOKBACK:]
        sig = rec.std(ddof=1).clip(lower=1.0)
        if rule == "sharpe":
            yrs = len(hist) / 252
            s_full = hist.mean() / hist.std(ddof=1) * np.sqrt(252)
            w = yrs / (yrs + K)
            b = (w * s_full + (1 - w) * S_PRIOR).clip(lower=0.0)
            b = b / b.sum()
            for _ in range(10):
                over = b > CAP
                if not over.any():
                    break
                ex = (b[over] - CAP).sum(); b[over] = CAP; b[~over] += ex * b[~over] / b[~over].sum()
        else:
            b = pd.Series(1.0 / len(sig), index=sig.index)
        raw = (b / sig).values
        vol = float(np.sqrt(raw @ rec.cov().values @ raw))
        out[first] = (raw, vol)
    return out


def sizes_at(raw, vol, target, lo=1, hi=20):
    return np.clip(np.round(raw * target / vol), lo, hi)


def cushion_sim(K_: pd.DataFrame, W: dict, Z: float, target_profit: float | None, mll: float, trailing: bool,
                since: str, horizon: int | None = None, buffer: float = 250, fixed_target: float | None = None,
                drift_cut: pd.Series | None = None):
    """Start an account on every day >= since. Book vol target = cushion / Z (or fixed_target), sizes recomputed daily
    from that month's weights. Ends at the profit target (combine), the floor, or after `horizon` days (funded)."""
    X = K_.values if drift_cut is None else (K_ - drift_cut).values
    days = K_.index
    mkeys = sorted(W)
    midx = np.searchsorted(np.array(mkeys, dtype="datetime64[ns]"), days.values, side="right") - 1
    starts = np.flatnonzero(days >= pd.Timestamp(since))
    res = []
    for s in starts:
        bal = peak = 0.0
        out = None
        n_end = len(days) if horizon is None else min(len(days), s + horizon)
        for k in range(s, n_end):
            if midx[k] < 0:
                break
            raw, vol = W[mkeys[midx[k]]]
            floor = min(peak - mll, 0.0) if trailing else -mll
            tgt = fixed_target if fixed_target is not None else max(bal - floor, 0) / Z
            sz = sizes_at(raw, vol, tgt)
            bal += float(sz @ X[k])
            if trailing:
                peak = max(peak, bal)
            floor = min(peak - mll, 0.0) if trailing else -mll
            if bal <= floor + buffer:
                out = ("fail", k - s + 1, bal); break
            if target_profit is not None and bal >= target_profit:
                out = ("pass", k - s + 1, bal); break
        if out is None:
            if horizon is not None and n_end - s == horizon:
                out = ("survive", horizon, bal)
            else:
                continue
        res.append(out)
    return res
