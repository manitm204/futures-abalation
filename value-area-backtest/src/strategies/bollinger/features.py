"""Candidate entry features for the Bollinger feature screen (scripts/bb_feature_screen.py).

Every feature is a value known at a day-session bar's CLOSE (the decision bar of a close-based entry), built
from day-session bars only (like the bands), and returned on day-session positions (index = data.pos_of[k]).
Directional features are raw (+ = up); the screen multiplies them by the trade's side, so "+ = with the trade".

  ema200     (close - EMA(200)) / ATR(14)                          trend alignment
  htf        (close - daily EMA(20) as of the previous session) / ATR(14)   higher-timeframe alignment
  adx        ADX(14)                                               trend strength
  slope      (mid - mid 5 bars ago) / (5 x ATR(14))                middle-band slope (per base length)
  rsi2, rsi14, rsi2_chg = RSI(2) - RSI(2) one bar ago
  rvol       volume / mean volume of the same time-of-day bar over the previous 20 sessions
  vwap       (close - session VWAP of the day-session bars) / ATR(14)
  bw_pct     percentile of the Bollinger bandwidth 2 x SD(length) / mid among the last 500 bars (per length)
  bw_chg     bandwidth / bandwidth 5 bars ago - 1                  (per length)
  atr_pct    percentile of ATR(14) among the last 500 bars
  body       (close - open) / (high - low);  clv = (close - low) / (high - low)
  gap        (the session's first open - the previous session's last close) / ATR(14) at the previous close
  minutes    minutes from the session open to this bar's close
"""

from __future__ import annotations

import numpy as np
import pandas as pd
from numpy.lib.stride_tricks import sliding_window_view

from src.features.adx import wilder_adx
from src.strategies.bollinger.backtest import BBData, rolling_mean_sd
from src.strategies.linreg_trendlines import pine

PCT_BARS = 500
SLOPE_BARS = 5
RVOL_SESSIONS = 20
HTF_EMA = 20


def rolling_pct(x: np.ndarray, n: int) -> np.ndarray:
    """Share of the last n values (including this one) that are <= this one; NaN until n finite values."""
    out = np.full(len(x), np.nan)
    if len(x) < n:
        return out
    w = sliding_window_view(x, n)
    cur = x[n - 1:]
    with np.errstate(invalid="ignore"):
        out[n - 1:] = (w <= cur[:, None]).mean(axis=1)
    bad = ~np.isfinite(w).all(axis=1)
    out[n - 1:][bad] = np.nan
    return out


def common_features(data: BBData) -> dict[str, np.ndarray]:
    """Features that do not depend on the base config (day-session positions)."""
    def build():
        o, h, l, c = data.open, data.high, data.low, data.close
        vol = data._df["volume"].to_numpy().astype(float)[data.rth_ah]
        atr = pine.atr(h, l, c, 14)
        f: dict[str, np.ndarray] = {}
        with np.errstate(invalid="ignore", divide="ignore"):
            f["ema200"] = (c - pine.ema(c, 200)) / atr
            # daily EMA(20) of session closes, used from the next session on
            last = data.day_end_idx
            d_ema = pine.ema(c[last], HTF_EMA)
            prev_ema = np.concatenate([[np.nan], d_ema[:-1]])[data.sess]
            f["htf"] = (c - prev_ema) / atr
            f["adx"] = wilder_adx(h, l, c, 14)
            r2 = pine.rsi(c, 2)
            f["rsi2"] = r2
            f["rsi2_chg"] = r2 - np.concatenate([[np.nan], r2[:-1]])
            f["rsi14"] = pine.rsi(c, 14)
            # relative volume vs the same time-of-day bar over the previous RVOL_SESSIONS sessions
            tod = pd.Series(data.tod)
            mean_prev = (pd.Series(vol).groupby(tod).transform(
                lambda s: s.shift(1).rolling(RVOL_SESSIONS, min_periods=RVOL_SESSIONS).mean())).to_numpy()
            f["rvol"] = vol / mean_prev
            # session VWAP of the day-session bars
            hlc3 = (h + l + c) / 3.0
            sess = data.sess
            cpv = pd.Series(hlc3 * vol).groupby(sess).cumsum().to_numpy()
            cv = pd.Series(vol).groupby(sess).cumsum().to_numpy()
            f["vwap"] = (c - np.where(cv > 0, cpv / cv, np.nan)) / atr
            f["atr_pct"] = rolling_pct(atr, PCT_BARS)
            rng = h - l
            f["body"] = np.where(rng > 0, (c - o) / rng, 0.0)
            f["clv"] = np.where(rng > 0, (c - l) / rng, 0.5)
            first = data.day_start_idx
            gap_s = np.full(len(first), np.nan)
            gap_s[1:] = (o[first[1:]] - c[last[:-1]]) / atr[last[:-1]]
            f["gap"] = gap_s[sess]
            f["minutes"] = (data.tod - data.tod[data.sess_start] + data.tf_minutes).astype(float)
        return f
    return data.cached(("features",), build)


def length_features(data: BBData, length: int) -> dict[str, np.ndarray]:
    """Features of the base's band length: middle-band slope and the Bollinger bandwidth regime."""
    def build():
        h, l, c = data.high, data.low, data.close
        atr = pine.atr(h, l, c, 14)
        mid, sd = rolling_mean_sd(c, length)
        with np.errstate(invalid="ignore", divide="ignore"):
            mid_prev = np.concatenate([np.full(SLOPE_BARS, np.nan), mid[:-SLOPE_BARS]])
            bw = 2.0 * sd / mid
            bw_prev = np.concatenate([np.full(SLOPE_BARS, np.nan), bw[:-SLOPE_BARS]])
            return {"slope": (mid - mid_prev) / (SLOPE_BARS * atr), "bw_pct": rolling_pct(bw, PCT_BARS),
                    "bw_chg": bw / bw_prev - 1.0}
    return data.cached(("features_len", length), build)


# ------------------------------------------------------------------------------------------------
# The filter catalog: fixed rules written before the screen ran. `s` = the trade's side (+1 / -1).
# Each rule maps (feature columns, side) -> keep mask.
# ------------------------------------------------------------------------------------------------
FILTERS: dict[str, tuple[str, object]] = {
    # trend alignment
    "ema200_with":     ("trend",     lambda f, s: s * f["ema200"] > 0),
    "ema200_against":  ("trend",     lambda f, s: s * f["ema200"] < 0),
    "htf_with":        ("trend",     lambda f, s: s * f["htf"] > 0),
    "htf_against":     ("trend",     lambda f, s: s * f["htf"] < 0),
    # trend strength
    "adx_lt20":        ("strength",  lambda f, s: f["adx"] < 20),
    "adx_20_25":       ("strength",  lambda f, s: (f["adx"] >= 20) & (f["adx"] <= 25)),
    "adx_gt25":        ("strength",  lambda f, s: f["adx"] > 25),
    # middle-band slope (ATR per bar)
    "slope_flat":      ("slope",     lambda f, s: np.abs(f["slope"]) < 0.05),
    "slope_with":      ("slope",     lambda f, s: s * f["slope"] > 0.05),
    "slope_against":   ("slope",     lambda f, s: s * f["slope"] < -0.05),
    # RSI
    "rsi2_stretched":  ("rsi",       lambda f, s: np.where(s > 0, f["rsi2"] < 15, f["rsi2"] > 85)),
    "rsi2_turn":       ("rsi",       lambda f, s: s * f["rsi2_chg"] > 0),
    "rsi14_with":      ("rsi",       lambda f, s: s * (f["rsi14"] - 50) > 5),
    "rsi14_against":   ("rsi",       lambda f, s: s * (f["rsi14"] - 50) < -5),
    # relative volume
    "rvol_high":       ("volume",    lambda f, s: f["rvol"] > 1.5),
    "rvol_low":        ("volume",    lambda f, s: f["rvol"] < 0.8),
    # VWAP
    "vwap_with":       ("vwap",      lambda f, s: s * f["vwap"] > 0),
    "vwap_against":    ("vwap",      lambda f, s: s * f["vwap"] < 0),
    "vwap_far":        ("vwap",      lambda f, s: np.abs(f["vwap"]) > 1.0),
    # bandwidth regime / change
    "bw_low":          ("bandwidth", lambda f, s: f["bw_pct"] < 1 / 3),
    "bw_high":         ("bandwidth", lambda f, s: f["bw_pct"] > 2 / 3),
    "bw_expanding":    ("bandwidth", lambda f, s: f["bw_chg"] > 0),
    "bw_contracting":  ("bandwidth", lambda f, s: f["bw_chg"] < 0),
    # ATR regime
    "atr_low":         ("atr",       lambda f, s: f["atr_pct"] < 1 / 3),
    "atr_high":        ("atr",       lambda f, s: f["atr_pct"] > 2 / 3),
    # candle confirmation
    "candle_confirm":  ("candle",    lambda f, s: (s * f["body"] > 0) & np.where(s > 0, f["clv"] > 2 / 3, f["clv"] < 1 / 3)),
    "candle_against":  ("candle",    lambda f, s: s * f["body"] < 0),
    # opening gap
    "gap_big":         ("gap",       lambda f, s: np.abs(f["gap"]) > 0.5),
    "gap_with":        ("gap",       lambda f, s: s * f["gap"] > 0.25),
    "gap_against":     ("gap",       lambda f, s: s * f["gap"] < -0.25),
    # trading window (minutes from the open to the decision close)
    "win_first_hour":  ("window",    lambda f, s: f["minutes"] <= 60),
    "win_midday":      ("window",    lambda f, s: (f["minutes"] > 60) & (f["minutes"] <= 240)),
    "win_late":        ("window",    lambda f, s: f["minutes"] > 240),
}

# Pre-registered combinations (the user's recipes), tested on the setups they were written for.
RECIPES: dict[str, tuple[tuple[str, ...], tuple[str, ...]]] = {
    "R1 low ADX + flat slope (mean reversion)": (("adx_lt20", "slope_flat"), ("fade_close", "fade_reentry")),
    "R2 RSI(2) recovery + candle confirmation (re-entry)": (("rsi2_turn", "candle_confirm"), ("fade_reentry", "fade_close")),
    "R3 higher-timeframe alignment + RSI momentum (trend pullback)": (("htf_with", "rsi14_with"), ("trend_pullback",)),
}

FEATURE_COLS = ("ema200", "htf", "adx", "slope", "rsi2", "rsi2_chg", "rsi14", "rvol", "vwap", "bw_pct", "bw_chg",
                "atr_pct", "body", "clv", "gap", "minutes")


def trade_features(data: BBData, length: int, signal_ah: np.ndarray) -> dict[str, np.ndarray]:
    """Every feature at each trade's decision bar (all-hours indices -> day-session positions)."""
    pos = data.pos_of[signal_ah]
    if (pos < 0).any():
        raise ValueError("a decision bar is not a day-session bar")
    f = {**common_features(data), **length_features(data, length)}
    return {k: f[k][pos] for k in FEATURE_COLS}
