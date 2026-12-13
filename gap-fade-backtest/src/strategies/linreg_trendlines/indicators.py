"""Indicators for the Linreg & Trendlines strategy.

Ported from the public Pine source (fetched 2026-12-02, see pine/SOURCES.md):
  * `linreg_channel`        : the regression channel of [_ParkF]Linreg & Trendlines (zdmre's code)
  * `parkf_falling_lines` /
    `trendline_breaks`      : the script's primary / secondary trendlines through pivot highs
  * `session_vwap`          : ta.vwap (hlc3, volume), anchored at each CME session (18:00 NY)
  * `donchian_state`        : zard96's Donchian trendline signal held as a state (entry -> +1, exit -> 0)
The Chandelier Exit and zard96's Donchian trendline are the Trendline Hedge ports
(src/strategies/trendline_hedge/indicators.py). Everything is causal: outputs at bar t use bars <= t only.
"""

from __future__ import annotations

import math

import numpy as np

from src.strategies.linreg_trendlines import pine
from src.strategies.trendline_hedge.indicators import donchian_trendline


# ----------------------------------------------------------------------------------------------
# Linear regression channel  ([_ParkF]Linreg & Trendlines, calcSlope + calcDev)
# ----------------------------------------------------------------------------------------------

def _linreg_direct(y: np.ndarray, L: int, ts: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """calcSlope + calcDev refitted on each window ending at the bars `ts` (values relative to the
    current close, so no cancellation): O(len(ts) * L)."""
    from numpy.lib.stride_tricks import sliding_window_view as sw
    x = np.arange(1, L + 1, dtype=float)
    sx, sxx = x.sum(), (x * x).sum()
    w = sw(y, L)[ts - (L - 1)][:, ::-1]                  # w[:, i] = source[t - i]
    ref = w[:, :1]
    d = w - ref
    sy = d.sum(axis=1)
    slope = (L * (d @ x) - sx * sy) / (L * sxx - sx * sx)
    icpt = sy / L - slope * sx / L + slope
    res = d - (icpt[:, None] + slope[:, None] * (x[None, :] - 1.0))
    return icpt + ref[:, 0], np.sqrt((res * res).sum(axis=1) / (L - 1))


def linreg_channel(src: np.ndarray, length: int) -> dict[str, np.ndarray]:
    """The script computes the channel only on `barstate.islast`, so on a historical chart it exists
    on the last bar alone. Live, every new bar is the last bar, so we rebuild it at every bar close
    from the last `length` values of the source (incl. the current bar):
      calcSlope: per = i + 1 for source[i], i = 0 (current) .. length-1; least squares of source on per;
                 intercept = the fitted value at per = 1 (the current bar) = the channel's right end
      calcDev  : stdDev = sqrt(sum over the window of (source - fitted)^2 / (length - 1))
      bands    : endPrice +/- k * stdDev  (the script draws k = 1, 2, 3; useUpperDevInput is fixed true)
    Returns `mid` (the regression value at the current bar) and `sd` per bar; na for the first
    length-1 bars (and for length <= 1, as in the script)."""
    y = np.asarray(src, dtype=float)
    n = len(y)
    mid = np.full(n, np.nan)
    sd = np.full(n, np.nan)
    L = int(length)
    if L <= 1 or n < L:
        return {"mid": mid, "sd": sd}
    x = np.arange(1, L + 1, dtype=float)
    sx, sxx = x.sum(), (x * x).sum()
    den = L * sxx - sx * sx
    sxx_c = sxx - sx * sx / L
    # Running totals: moving from bar t to t+1 adds one close and drops the oldest, so each window's
    # sums come from differences of cumulative sums (O(n) for any length) instead of refitting all
    # `length` closes. To keep rounding small the cumulative sums restart every `block` bars and
    # use values relative to a close inside the block. Over 2018-2022 on NQ/ES/GC/CL this matches
    # the direct per-window fit to ~1e-10 relative and gives identical band crosses
    # (tests/unit/test_linreg_trendlines.py checks it against the Pine loop).
    block = 1024
    for s in range(L - 1, n, block):
        e = min(n, s + block)
        seg = y[s - L + 1:e]
        ref = seg[L - 1] if np.isfinite(seg[L - 1]) else np.nanmean(seg)
        d = np.nan_to_num(seg - ref)                     # a na only spoils its own windows (masked below)
        k = np.arange(len(seg), dtype=float)
        P0 = np.concatenate([[0.0], np.cumsum(d)])
        P1 = np.concatenate([[0.0], np.cumsum(k * d)])
        P2 = np.concatenate([[0.0], np.cumsum(d * d)])
        p = np.arange(L - 1, len(seg))                   # window = seg[p-L+1 .. p], current bar at p
        S0 = P0[p + 1] - P0[p + 1 - L]                   # sum of d
        S2 = P2[p + 1] - P2[p + 1 - L]                   # sum of d^2
        Sxd = (p + 1) * S0 - (P1[p + 1] - P1[p + 1 - L]) # sum of per * d, per = p - k + 1
        slope = (L * Sxd - sx * S0) / den
        icpt = S0 / L - slope * sx / L + slope           # fitted value at per = 1 (the current bar)
        sxy_c = Sxd - sx * S0 / L
        ssr = S2 - S0 * S0 / L - sxy_c * sxy_c / sxx_c   # OLS residual sum of squares
        mid[s:e] = icpt + ref
        sd[s:e] = np.sqrt(np.maximum(ssr, 0.0) / (L - 1))
        # The residual sum is a difference of block-sized sums; when the fit is almost perfect
        # (flat prices, very short channels) its rounding is no longer small next to it, so refit
        # those few windows directly.
        weak = np.flatnonzero(ssr <= 1e-9 * P2[p + 1])
        if len(weak):
            ts = s + weak
            m_, s_ = _linreg_direct(y, L, ts)
            mid[ts], sd[ts] = m_, s_
    bad = ~np.isfinite(y)
    if bad.any():                                       # any na in the window -> na
        cnt = np.convolve(bad.astype(float), np.ones(L))[:n]
        mid[cnt > 0] = np.nan
        sd[cnt > 0] = np.nan
    return {"mid": mid, "sd": sd}


def linreg_breaks(c: np.ndarray, mid: np.ndarray, sd: np.ndarray, band: float) -> np.ndarray:
    """Close crosses above the upper band k = `band`: close[t] > up[t] and close[t-1] <= up[t-1],
    each side judged against the channel as it stood at that bar's close (k = 0: the regression line)."""
    up = mid + band * sd
    c1 = np.concatenate([[np.nan], c[:-1]])
    up1 = np.concatenate([[np.nan], up[:-1]])
    with np.errstate(invalid="ignore"):
        return (c > up) & (c1 <= up1)


# ----------------------------------------------------------------------------------------------
# Trendlines  ([_ParkF]Linreg & Trendlines, a_f_trendline / b_f_trendline)
# ----------------------------------------------------------------------------------------------

EXTENSION_MULT = {"25": 1, "50": 2, "75": 3, "100": 4, "150": 6, "200": 8, "300": 12, "400": 16, "500": 20,
                  "750": 30, "1000": 40}


def parkf_falling_lines(o, h, l, c, t_ms, *, length: int, ext_mult: int, log_chart: bool = True,
                        tie: str = "left_strict") -> list[tuple]:
    """The falling resistance lines the script draws through consecutive pivot highs.
      o = open[1] ; pivot source = close > open[1] ? high : low
      a_high_point = ta.pivothigh(src, length, length / 2)       (right = floor(length / 2), see SOURCES)
      Ay = fixnan(pivot) ; when ta.change(Ay) != 0 at bar t:
          Ax = time[length/2] (the pivot bar), By = Ay[1], Bx = Ax[1] (the previous pivot's bar time)
          slope = (ln Ay - ln By) / (Ax - Bx)   (log_chart = true, the default; per millisecond)
          the line is drawn only when slope < 0 (pivot highs: falling lines only)
          from (Bx, By) to (Axbis, Aybis), Axbis = Ax + ext_mult * 25 * (time - time[1]), extend none
    Returns [(t_drawn, Bx, By, slope, x_end)] in drawing order. A line's value at time T (Bx <= T <= x_end)
    is By * exp(slope * (T - Bx)) (log chart) or By + slope * (T - Bx)."""
    o1 = np.concatenate([[np.nan], o[:-1]])
    with np.errstate(invalid="ignore"):
        srcv = np.where(c > o1, h, l)
    right = int(length) // 2
    piv = pine.pivots(srcv, int(length), right, high=True, tie=tie)
    lines = []
    ay = np.nan
    ax = 1
    for t in np.flatnonzero(~np.isnan(piv)):
        t = int(t)
        v = piv[t]
        if math.isnan(ay):                       # first pivot: ta.change(Ay) is na, no line
            ay, ax = v, int(t_ms[t - right])
            continue
        if v == ay:                              # change == 0: nothing updates
            continue
        by, bx = ay, ax
        ay, ax = v, int(t_ms[t - right])
        if ax == bx:
            continue
        if log_chart and (ay <= 0 or by <= 0):     # math.log of a non-positive price is na: no line
            continue
        slope = (math.log(ay) - math.log(by)) / (ax - bx) if log_chart else (ay - by) / (ax - bx)
        if slope < 0:
            bar_time = int(t_ms[t] - t_ms[t - 1]) if t > 0 else 0
            lines.append((t, bx, by, slope, ax + ext_mult * bar_time * 25))
    return lines


def trendline_breaks(c: np.ndarray, t_ms: np.ndarray, lines: list[tuple], log_chart: bool = True) -> np.ndarray:
    """Close crosses above a drawn falling line: close[t] > L(t) and close[t-1] <= L(t-1), for a line
    drawn by bar t-1's close (t > t_drawn) whose segment still covers bar t (time[t] <= x_end)."""
    n = len(c)
    out = np.zeros(n, bool)
    for td, bx, by, slope, x_end in lines:
        t0 = td + 1
        t1 = int(np.searchsorted(t_ms, x_end, side="right")) - 1
        if t1 < t0:
            continue
        idx = np.arange(t0 - 1, t1 + 1)                     # t0-1 supplies the previous bar
        dt = (t_ms[idx] - bx).astype(float)
        lv = by * np.exp(slope * dt) if log_chart else by + slope * dt
        cc = c[idx]
        x = (cc[1:] > lv[1:]) & (cc[:-1] <= lv[:-1])
        out[idx[1:][x]] = True
    return out


# ----------------------------------------------------------------------------------------------
# Chandelier long stop (everget), the part this long-only strategy uses
# ----------------------------------------------------------------------------------------------

def chandelier_long_stop(c: np.ndarray, hi: np.ndarray, atr: np.ndarray, mult: float) -> np.ndarray:
    """`long_stop` of `trendline_hedge.indicators.chandelier` with the multiple-free pieces passed in
    (hi = ta.highest(close, lookback), atr = ta.atr(atr_len)), so they are computed once per data set
    and only this ratchet reruns when the multiple changes:
      longStop = highest - mult * atr ; longStop := close[1] > longStopPrev ? max(longStop, longStopPrev) : longStop
    Same operations in the same order on plain floats; tests check it equals the full port."""
    raw = (hi - mult * atr).tolist()
    cl = c.tolist()
    out = [math.nan] * len(raw)
    prev = math.nan
    c1 = math.nan
    for t, r in enumerate(raw):
        lsp = prev if prev == prev else r                  # nz(longStop[1], longStop)
        cur = (lsp if lsp > r else r) if c1 > lsp else r   # max(r, lsp) inlined; na comparisons are false
        out[t] = cur
        prev = cur
        c1 = cl[t]
    return np.array(out, dtype=float)


# ----------------------------------------------------------------------------------------------
# Session VWAP and the Donchian trendline state
# ----------------------------------------------------------------------------------------------

def session_vwap(h, l, c, v, session) -> np.ndarray:
    """ta.vwap(hlc3) anchored at each session (`session` = the CME trading date, which rolls at 18:00 NY).
    na until the session has traded volume."""
    hlc3 = (h + l + c) / 3.0
    pv, vv = hlc3 * v, v.astype(float)
    start = np.concatenate([[True], session[1:] != session[:-1]])
    grp = np.cumsum(start) - 1
    cpv, cv = np.cumsum(pv), np.cumsum(vv)
    first = np.flatnonzero(start)
    base_pv = np.concatenate([[0.0], cpv])[first][grp]
    base_v = np.concatenate([[0.0], cv])[first][grp]
    num, den = cpv - base_pv, cv - base_v
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(den > 0, num / den, np.nan)


def donchian_state(h, l, c, *, length: int = 60) -> np.ndarray:
    """zard96's Donchian Trendline strategy as a signal state: +1 from a long entry (the close crosses
    the falling upper line), back to 0 on its long exit (crossunder of the rising lower line or of
    donchian_mid[1]); an exit while already 0 changes nothing. 'Bullish' = state +1."""
    r = donchian_trendline(h, l, c, length=length)
    ev = np.where(r["long_entry"], 1.0, np.where(r["x_lower"] | r["x_mid"], 0.0, np.nan))
    idx = np.maximum.accumulate(np.where(~np.isnan(ev), np.arange(len(c)), -1))   # last event so far
    return np.where(idx >= 0, ev[np.maximum(idx, 0)], 0.0)
