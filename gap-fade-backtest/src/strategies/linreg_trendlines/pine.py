"""Pine Script built-ins (copied from ../trendline_hedge/pine.py), reproduced on numpy arrays.

All functions are causal: output[t] uses inputs[0..t] only. NaN stands for Pine `na`.
"""

from __future__ import annotations

import math

import numpy as np
import pandas as pd


def rma(x: np.ndarray, n: int) -> np.ndarray:
    """ta.rma: Wilder smoothing, alpha = 1/n, seeded with the SMA of the first n non-na values."""
    out = np.full(len(x), np.nan)
    start = None
    acc, cnt = 0.0, 0
    for t in range(len(x)):
        v = x[t]
        if start is None:
            if math.isnan(v):
                continue
            acc += v
            cnt += 1
            if cnt == n:
                start = t
                out[t] = acc / n
        else:
            prev = out[t - 1]
            out[t] = prev + (v - prev) / n if not math.isnan(v) else prev
    return out


def true_range(h: np.ndarray, l: np.ndarray, c: np.ndarray) -> np.ndarray:
    """ta.tr(false): high-low on the first bar, else max(h-l, |h-c1|, |l-c1|)."""
    c1 = np.concatenate([[np.nan], c[:-1]])
    tr = np.maximum(h - l, np.maximum(np.abs(h - c1), np.abs(l - c1)))
    tr[0] = h[0] - l[0]
    return tr


def atr(h, l, c, n: int) -> np.ndarray:
    """ta.atr: RMA of the true range (Wilder)."""
    return rma(true_range(h, l, c), n)


def ema(x: np.ndarray, n: int) -> np.ndarray:
    """ta.ema: alpha = 2/(n+1), seeded with the SMA of the first n values."""
    out = np.full(len(x), np.nan)
    if len(x) < n:
        return out
    a = 2.0 / (n + 1)
    out[n - 1] = x[:n].mean()
    # Recursive part via pandas' exact adjust=False EWM on the tail, re-seeded.
    tail = np.concatenate([[out[n - 1]], x[n:]])
    out[n - 1:] = pd.Series(tail).ewm(alpha=a, adjust=False).mean().to_numpy()
    return out


def rsi(src: np.ndarray, n: int) -> np.ndarray:
    """ta.rsi: RMA of gains / losses; 100 when no losses, 0 when no gains."""
    ch = np.concatenate([[np.nan], np.diff(src)])
    up = rma(np.where(np.isnan(ch), np.nan, np.maximum(ch, 0.0)), n)
    dn = rma(np.where(np.isnan(ch), np.nan, np.maximum(-ch, 0.0)), n)
    with np.errstate(divide="ignore", invalid="ignore"):
        r = 100.0 - 100.0 / (1.0 + up / dn)
    r = np.where(dn == 0, 100.0, np.where(up == 0, 0.0, r))
    r[np.isnan(up) | np.isnan(dn)] = np.nan
    return r


def highest(x: np.ndarray, n: int) -> np.ndarray:
    """ta.highest(x, n): max of the last n values incl. the current one; na for the first n-1."""
    return pd.Series(x).rolling(n, min_periods=n).max().to_numpy()


def lowest(x: np.ndarray, n: int) -> np.ndarray:
    return pd.Series(x).rolling(n, min_periods=n).min().to_numpy()


# Pivot tie rule. TradingView does not document how ties are handled. Default: a bar on the LEFT
# that is >= the candidate kills the pivot, a bar on the RIGHT must be strictly greater to kill it,
# so of two equal adjacent highs the left one is the pivot. "strict" kills on >= both sides
# (equal highs give no pivot). Configurable; see ASSUMPTIONS.md.
PIVOT_TIE_RULES = ("left_strict", "strict")


def pivots(x: np.ndarray, left: int, right: int, *, high: bool, tie: str = "left_strict") -> np.ndarray:
    """ta.pivothigh / ta.pivotlow. out[t] = x[t-right] if that bar is a pivot, known at bar t."""
    n = len(x)
    out = np.full(n, np.nan)
    if n < left + right + 1:
        return out
    y = x if high else -x
    from numpy.lib.stride_tricks import sliding_window_view as sw
    w = sw(y, left + right + 1)  # w[s] covers bars s..s+left+right, centre s+left
    centre = w[:, left]
    lw, rw = w[:, :left], w[:, left + 1:]
    ok_left = (lw < centre[:, None]).all(axis=1)
    ok_right = (rw <= centre[:, None]).all(axis=1) if tie == "left_strict" else (rw < centre[:, None]).all(axis=1)
    ok = ok_left & ok_right & ~np.isnan(centre)
    t = np.arange(len(centre)) + left + right
    out[t[ok]] = x[t[ok] - right]
    return out
