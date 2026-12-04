"""Causal Wilder ADX (copied from ../ma-crossover-backtest/src/strategies/rsi_divergence/backtest.py,
where it is unit-tested against a reference; TradingView ta.dmi convention)."""

from __future__ import annotations

import numpy as np


def _rma(x: np.ndarray, period: int, start: int) -> np.ndarray:
    """Wilder smoothing of x[start:], seeded with the mean of its first `period` values
    (first defined at start + period - 1); NaN before that."""
    out = np.full(len(x), np.nan)
    seed_end = start + period
    if seed_end > len(x):
        return out
    prev = x[start:seed_end].mean()
    out[seed_end - 1] = prev
    for t in range(seed_end, len(x)):
        prev += (x[t] - prev) / period
        out[t] = prev
    return out


def wilder_adx(high: np.ndarray, low: np.ndarray, close: np.ndarray, period: int = 14) -> np.ndarray:
    """RMA-smoothed TR/+DM/-DM, DX = 100|+DI - -DI| / (+DI + -DI), ADX = RMA(DX).
    ADX_t uses bars <= t; first defined at index 2 * period - 1."""
    n = len(close)
    out = np.full(n, np.nan)
    if n < 2 * period:
        return out
    up = np.r_[np.nan, high[1:] - high[:-1]]
    dn = np.r_[np.nan, low[:-1] - low[1:]]
    pdm = np.where((up > dn) & (up > 0), up, 0.0)
    mdm = np.where((dn > up) & (dn > 0), dn, 0.0)
    tr = np.r_[np.nan, np.maximum.reduce([high[1:] - low[1:], np.abs(high[1:] - close[:-1]),
                                          np.abs(low[1:] - close[:-1])])]
    s_tr, s_p, s_m = _rma(tr, period, 1), _rma(pdm, period, 1), _rma(mdm, period, 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        pdi, mdi = 100 * s_p / s_tr, 100 * s_m / s_tr
        dx = np.where(pdi + mdi > 0, 100 * np.abs(pdi - mdi) / (pdi + mdi), 0.0)
    dx[: period] = np.nan
    return _rma(dx, period, period)
