"""Hand-written checks of the Linreg & Trendlines indicator ports against literal, bar-by-bar
translations of the Pine source (pine/SOURCES.md)."""

from __future__ import annotations

import math

import numpy as np
import pytest

from src.strategies.linreg_trendlines import indicators as ind
from src.strategies.linreg_trendlines import pine


def _walk(n=1500, seed=3):
    rng = np.random.default_rng(seed)
    c = 15000 * np.exp(np.cumsum(rng.normal(0, 0.0015, n)))
    o = np.concatenate([[c[0]], c[:-1]]) * (1 + rng.normal(0, 0.0003, n))
    h = np.maximum(o, c) * (1 + np.abs(rng.normal(0, 0.0008, n)))
    l = np.minimum(o, c) * (1 - np.abs(rng.normal(0, 0.0008, n)))
    t_ms = 1_600_000_000_000 + np.arange(n, dtype=np.int64) * 300_000
    t_ms[700:] += 3_600_000                       # a one-hour gap (the daily break)
    return o, h, l, c, t_ms


def _pine_channel(src, L, t):
    """calcSlope + calcDev exactly as written, evaluated as if bar t were the last bar."""
    sumX = sumY = sumXSqr = sumXY = 0.0
    for i in range(L):
        val = src[t - i]
        per = i + 1.0
        sumX += per; sumY += val; sumXSqr += per * per; sumXY += val * per
    slope = (L * sumXY - sumX * sumY) / (L * sumXSqr - sumX * sumX)
    average = sumY / L
    intercept = average - slope * sumX / L + slope
    acc = 0.0
    val = intercept
    for j in range(L):
        price = src[t - j] - val
        acc += price * price
        val += slope
    return intercept, math.sqrt(acc / (L - 1))


@pytest.mark.parametrize("L", [2, 50, 100])
def test_linreg_channel_matches_pine_loop(L):
    _, _, _, c, _ = _walk(600)
    ch = ind.linreg_channel(c, L)
    assert np.isnan(ch["mid"][: L - 1]).all()
    for t in range(L - 1, 600, 37):
        mid, sd = _pine_channel(c, L, t)
        assert ch["mid"][t] == pytest.approx(mid, rel=1e-11)
        assert ch["sd"][t] == pytest.approx(sd, rel=1e-7, abs=1e-9)


def test_linreg_break_is_a_cross():
    c = np.array([1.0, 1.0, 1.0, 3.0, 3.5, 1.0, 4.0])
    mid = np.full(7, 1.0)
    sd = np.full(7, 1.0)
    got = ind.linreg_breaks(c, mid, sd, 1.0)          # upper = 2
    assert got.tolist() == [False, False, False, True, False, False, True]


def _pine_lines(o, h, l, c, t_ms, length, ext_mult):
    """a_f_trendline exactly as written (var state, fixnan, ta.change), log chart."""
    o1 = np.concatenate([[np.nan], o[:-1]])
    srcv = np.where(c > o1, h, l)
    delay = length // 2
    piv = pine.pivots(srcv, length, delay, high=True)
    Ax, Bx, By, slope = 1, 1, 0.0, 0.0
    Ay_prev = np.nan
    lines = []
    for t in range(len(c)):
        Ay = piv[t] if not np.isnan(piv[t]) else Ay_prev
        ch = Ay - Ay_prev
        if not np.isnan(ch) and ch != 0:
            prevAx = Ax
            Ax = int(t_ms[t - delay])
            By = Ay_prev
            Bx = prevAx
            slope = (math.log(Ay) - math.log(By)) / (Ax - Bx)
            if slope * t_ms[t] < 0:
                lines.append((t, Bx, By, slope, Ax + ext_mult * int(t_ms[t] - t_ms[t - 1]) * 25))
        Ay_prev = Ay
    return lines


@pytest.mark.parametrize("length,ext", [(25, 2), (10, 1)])
def test_parkf_lines_match_pine_loop(length, ext):
    o, h, l, c, t_ms = _walk()
    got = ind.parkf_falling_lines(o, h, l, c, t_ms, length=length, ext_mult=ext)
    ref = [x for x in _pine_lines(o, h, l, c, t_ms, length, ext) if x[1] != 1]   # Pine's warm-up line (Bx = 1)
    got = [x for x in got if x[0] >= ref[0][0]] if ref else got
    assert len(got) == len(ref) > 5
    for a, b in zip(got, ref):
        assert a[0] == b[0] and a[1] == b[1] and a[4] == b[4]
        assert a[2] == pytest.approx(b[2]) and a[3] == pytest.approx(b[3])


def test_trendline_break_reference():
    o, h, l, c, t_ms = _walk()
    lines = ind.parkf_falling_lines(o, h, l, c, t_ms, length=10, ext_mult=1)
    got = ind.trendline_breaks(c, t_ms, lines)
    ref = np.zeros(len(c), bool)
    for t in range(1, len(c)):
        for td, bx, by, slope, x_end in lines:
            if t > td and t_ms[t] <= x_end:
                lv, lv1 = by * math.exp(slope * (t_ms[t] - bx)), by * math.exp(slope * (t_ms[t - 1] - bx))
                if c[t] > lv and c[t - 1] <= lv1:
                    ref[t] = True
    assert (got == ref).all() and ref.sum() > 3


def test_session_vwap_resets():
    h = np.array([2.0, 4.0, 6.0, 10.0])
    l = np.array([0.0, 2.0, 4.0, 8.0])
    c = np.array([1.0, 3.0, 5.0, 9.0])
    v = np.array([1.0, 3.0, 0.0, 2.0])
    s = np.array(["2020-01-02", "2020-01-02", "2020-01-03", "2020-01-03"], dtype="datetime64[D]")
    vw = ind.session_vwap(h, l, c, v, s)
    assert vw[0] == pytest.approx(1.0) and vw[1] == pytest.approx((1 + 9) / 4)
    assert np.isnan(vw[2]) and vw[3] == pytest.approx(9.0)


def test_donchian_state_holds_last_event():
    o, h, l, c, _ = _walk(3000, seed=7)
    from src.strategies.trendline_hedge.indicators import donchian_trendline
    r = donchian_trendline(h, l, c, length=60)
    st = ind.donchian_state(h, l, c, length=60)
    cur = 0
    for t in range(len(c)):
        if r["long_entry"][t]:
            cur = 1
        elif r["x_lower"][t] or r["x_mid"][t]:
            cur = 0
        assert st[t] == cur
    assert (st == 1).any() and (st == 0).any()


def test_nonpositive_prices_draw_no_log_line():
    """Back-adjusted CL goes below zero (April 2020); Pine's math.log is na there, so no line is drawn."""
    o, h, l, c, t_ms = _walk()
    shift = c.min() + 1.0
    o, h, l, c = o - shift, h - shift, l - shift, c - shift          # part of the series is now <= 0
    lines = ind.parkf_falling_lines(o, h, l, c, t_ms, length=10, ext_mult=1)
    assert all(by > 0 for _, _, by, _, _ in lines)
    ind.trendline_breaks(c, t_ms, lines)                             # runs without error


def test_linreg_channel_running_totals_match_direct_fit():
    """The running-totals channel against a direct per-window fit on a long series (several cumulative-
    sum blocks), with a na inside: windows that touch it are na, all others agree."""
    _, _, _, c, _ = _walk(5000, seed=11)
    c = c.copy()
    c[3000] = np.nan
    for L in (7, 100, 240):
        ch = ind.linreg_channel(c, L)
        for t in range(L - 1, 5000):
            w = c[t - L + 1:t + 1][::-1]                      # w[i] = source[t - i]
            if np.isnan(w).any():
                assert np.isnan(ch["mid"][t]) and np.isnan(ch["sd"][t])
                continue
            per = np.arange(1, L + 1, dtype=float)
            slope, icpt0 = np.polyfit(per, w, 1)
            fit = icpt0 + slope * per
            assert ch["mid"][t] == pytest.approx(fit[0], rel=1e-10)
            assert ch["sd"][t] == pytest.approx(math.sqrt(((w - fit) ** 2).sum() / (L - 1)), rel=1e-6)


@pytest.mark.parametrize("mult,lookback", [(3.0, 22), (2.0, 22), (3.7, 18), (0.5, 30)])
def test_chandelier_long_stop_equals_full_port(mult, lookback):
    from src.strategies.trendline_hedge.indicators import chandelier
    o, h, l, c, _ = _walk(4000, seed=5)
    ref = chandelier(h, l, c, atr_len=22, lookback=lookback, mult=mult)["long_stop"]
    got = ind.chandelier_long_stop(c, pine.highest(c, lookback), pine.atr(h, l, c, 22), mult)
    assert np.array_equal(got, ref, equal_nan=True)
