"""Bar-based backtester for Bollinger Band trading on futures (see config.py for the rules).

Bars, sessions and the day-session view are the Trendline Hedge's (`THData`, `aggregate_all_hours`), so
this family plugs into the same funnel, mark-to-market and random-entry code as Fibonacci / Linreg &
Trendlines. The one difference: every indicator here (the bands, their width calibration, ATR, EMA, ADX)
runs on the DAY-SESSION bars only, as one series rolling across sessions; the values are then placed back
on the all-hours bars (NaN on overnight bars, so no decision can be taken there). "The bar before" in a
setup is the previous day-session bar (the last bar of the previous session for a session's first bar).

Timing (indices are all-hours bar indices; TH conventions):
  * Decision at bar k's close (a day-session bar), fill at bar k+1's open, which must be a day-session bar
    of the same session inside the entry window (session open .. LAST_ENTRY_MINUTES before the close).
  * One position at a time; a signal that comes while a position is open (or before the account is free
    again) is skipped, and because signals are events (the first bar outside, the bar back inside, the
    2nd bar outside) it does not come back on the next bar.
  * Band exit: decision at bar j's close (j from the fill bar up to the session's second-to-last bar),
    filled at bar j+1's open. Stop: fill price -/+ stop_atr x ATR(14)[k], live inside every bar from the
    fill bar through the last bar held; fills at the worse of the bar's open and the stop, with stop
    slippage. Anything open at the session's last day-session bar exits at that close.
  * After an exit at bar x the next decision bar is >= x (a band exit at x's open frees bar x's close;
    a stop inside bar x frees bar x's close).
Sizing, fills and costs are the futures families' own (CostModel): as many whole contracts as equity covers
at full contract value, $2.50 per contract per side, 1 tick of slippage per side.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

import numpy as np
import pandas as pd
from numpy.lib.stride_tricks import sliding_window_view

from src.features.adx import wilder_adx
from src.strategies.bollinger.config import (
    ADX_BREAK_MIN,
    ADX_FADE_MAX,
    ADX_PERIOD,
    ATR_PERIOD,
    CAL_BARS,
    EMA_LENGTH,
    ATR_HIGH_PCT,
    LAST_ENTRY_MINUTES,
    SLOPE_FLAT_MAX,
    split_setup,
    split_stop,
)
from src.strategies.linreg_trendlines import pine
from src.strategies.trendline_hedge.backtest import (  # noqa: F401  (re-exports)
    EOD_EXIT,
    FORCED,
    SIGNAL_EXIT,
    STOP_EXIT,
    CostModel,
    SimResult,
    THData,
    aggregate_all_hours,
    scale_variable_costs,
)
from src.utils.config_models import ExecutionConfig


class BBData(THData):
    """THData plus day-session indicators placed back on the all-hours bars."""

    def __init__(self, bars) -> None:
        super().__init__(bars)
        A = self.A
        # entry-window bar: a day-session bar from the open until LAST_ENTRY_MINUTES before the close
        self.win_base = A.is_rth & (self.from_open >= 0)

    def window(self, last_entry: int) -> np.ndarray:
        return self.cached(("win", last_entry), lambda: self.win_base & (self.to_close > last_entry))

    def to_ah(self, x: np.ndarray, fill=np.nan) -> np.ndarray:
        """A day-session series -> all-hours bars (`fill` on overnight bars)."""
        if x.dtype == bool:
            out = np.zeros(self.A.n, bool)
        else:
            out = np.full(self.A.n, fill, dtype=float)
        out[self.rth_ah] = x
        return out


@dataclass(frozen=True)
class BBParams:
    """Free-valued strategy parameters (the config class restricts values to the grid lattice)."""

    symbol: str
    timeframe: str
    mode: str                  # fade / break
    trigger: str               # close / reentry / close2
    length: int
    mult: float
    band: str                  # sd / atr / pct
    filter: str                # none / ema200 / adx
    exit: str                  # mid / opposite / eod
    stop_atr: float
    adx_fade_max: float = ADX_FADE_MAX
    adx_break_min: float = ADX_BREAK_MIN
    ema_len: int = EMA_LENGTH
    cal_bars: int = CAL_BARS
    last_entry: int = LAST_ENTRY_MINUTES
    # v2 regime filters (applied on top of `filter`; 0 / False = off)
    adx_max: float = 0.0          # trade only when ADX(14) < adx_max
    slope_flat: bool = False      # trade only when |mid - mid 5 bars ago| / (5 x ATR(14)) < slope_max
    atr_high: bool = False        # trade only when ATR(14)'s percentile among the last 500 bars > atr_pct_min
    slope_max: float = SLOPE_FLAT_MAX
    atr_pct_min: float = ATR_HIGH_PCT

    @classmethod
    def from_config(cls, cfg) -> "BBParams":
        mode, trig = split_setup(cfg.setup)
        adx = getattr(cfg, "adx", "none")
        return cls(cfg.symbol, cfg.timeframe, mode, trig, int(cfg.length), float(cfg.mult), cfg.band,
                   getattr(cfg, "filter", "none"), cfg.exit, split_stop(cfg.stop),
                   adx_max=0.0 if adx == "none" else float(adx[2:]),
                   slope_flat=getattr(cfg, "slope", "none") == "flat",
                   atr_high=getattr(cfg, "atr", "none") == "high")

    @property
    def setup(self) -> str:
        return f"{self.mode}_{self.trigger}"


def as_params(cfg) -> BBParams:
    return cfg if isinstance(cfg, BBParams) else BBParams.from_config(cfg)


# ------------------------------------------------------------------------------------------------
# indicators (day-session series)
# ------------------------------------------------------------------------------------------------

def rolling_mean_sd(x: np.ndarray, n: int) -> tuple[np.ndarray, np.ndarray]:
    """SMA(n) and the POPULATION standard deviation (ddof = 0) of the last n values; NaN before n."""
    mean = np.full(len(x), np.nan)
    sd = np.full(len(x), np.nan)
    if len(x) >= n:
        w = sliding_window_view(x, n)
        mean[n - 1:] = w.mean(axis=1)
        sd[n - 1:] = w.std(axis=1, ddof=0)
    return mean, sd


def rolling_median(x: np.ndarray, n: int) -> np.ndarray:
    """Median of the last n values (all must be finite); NaN before that."""
    return pd.Series(x).rolling(n, min_periods=n).median().to_numpy()


def band_parts(data: BBData, length: int, cal_bars: int) -> dict:
    """Day-session mid, SD, ATR(length) and the two width calibrations of one band length."""
    def build():
        c, h, l = data.close, data.high, data.low
        mid, sd = rolling_mean_sd(c, length)
        atr_n = pine.atr(h, l, c, length)
        with np.errstate(invalid="ignore", divide="ignore"):
            c_atr = rolling_median(sd / atr_n, cal_bars)
            c_pct = rolling_median(sd / mid, cal_bars)
        ok = np.isfinite(mid) & np.isfinite(sd) & np.isfinite(atr_n) & np.isfinite(c_atr) & np.isfinite(c_pct)
        return {"mid": mid, "sd": sd, "atr": atr_n, "c_atr": c_atr, "c_pct": c_pct, "ok": ok}
    return data.cached(("parts", length, cal_bars), build)


def bands_rth(data: BBData, p: BBParams) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(mid, upper, lower) on day-session bars; NaN until every band type of this length is defined."""
    def build():
        q = band_parts(data, p.length, p.cal_bars)
        if p.band == "sd":
            w = p.mult * q["sd"]
        elif p.band == "atr":
            w = p.mult * q["atr"] * q["c_atr"]
        elif p.band == "pct":
            w = p.mult * q["mid"] * q["c_pct"]
        else:
            raise ValueError(f"Unknown band {p.band!r}")
        mid = np.where(q["ok"], q["mid"], np.nan)
        return mid, mid + w, mid - w
    return data.cached(("bands", p.length, p.mult, p.band, p.cal_bars), build)


def bands(data: BBData, p: BBParams) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """(mid, upper, lower) on all-hours bars (NaN on overnight bars)."""
    def build():
        return tuple(data.to_ah(x) for x in bands_rth(data, p))
    return data.cached(("bands_ah", p.length, p.mult, p.band, p.cal_bars), build)


def atr_stop(data: BBData) -> np.ndarray:
    """ATR(14) of the day-session bars, on all-hours bars (the stop distance)."""
    return data.cached(("atr_stop",), lambda: data.to_ah(pine.atr(data.high, data.low, data.close, ATR_PERIOD)))


def filter_ok(data: BBData, p: BBParams) -> tuple[np.ndarray, np.ndarray]:
    """(long allowed, short allowed) per all-hours bar, judged at that bar's close: the v1 `filter`
    AND the v2 regime filters (ADX below adx_max, flat middle band, high ATR regime)."""
    L, S = _base_filter(data, p)
    if not (p.adx_max > 0 or p.slope_flat or p.atr_high):
        return L, S
    reg = np.ones(data.A.n, bool)
    with np.errstate(invalid="ignore"):
        if p.adx_max > 0:
            reg &= _adx(data) < p.adx_max
        if p.slope_flat or p.atr_high:
            from src.strategies.bollinger.features import common_features, length_features
            if p.slope_flat:
                sl = data.cached(("slope_ah", p.length), lambda: data.to_ah(length_features(data, p.length)["slope"]))
                reg &= np.abs(sl) < p.slope_max
            if p.atr_high:
                ap = data.cached(("atr_pct_ah",), lambda: data.to_ah(common_features(data)["atr_pct"]))
                reg &= ap > p.atr_pct_min
    return L & reg, S & reg


def _adx(data: BBData) -> np.ndarray:
    return data.cached(("adx", ADX_PERIOD),
                       lambda: data.to_ah(wilder_adx(data.high, data.low, data.close, ADX_PERIOD)))


def _base_filter(data: BBData, p: BBParams) -> tuple[np.ndarray, np.ndarray]:
    n = data.A.n
    if p.filter == "none":
        t = np.ones(n, bool)
        return t, t
    if p.filter == "ema200":
        ema = data.cached(("ema", p.ema_len), lambda: data.to_ah(pine.ema(data.close, p.ema_len)))
        c = data.A.c
        with np.errstate(invalid="ignore"):
            return c > ema, c < ema
    if p.filter == "adx":
        adx = _adx(data)
        with np.errstate(invalid="ignore"):
            t = adx < p.adx_fade_max if p.mode == "fade" else adx > p.adx_break_min   # break / trend
        return t, t
    raise ValueError(f"Unknown filter {p.filter!r}")


def _prev(x: np.ndarray, k: int = 1) -> np.ndarray:
    out = np.zeros(len(x), bool)
    if len(x) > k:
        out[k:] = x[:-k]
    return out


def _first_pullback(outside: np.ndarray, touch: np.ndarray, length: int) -> np.ndarray:
    """Bar i fires when touch[i], the last bar outside the band (strictly before i) is at most `length`
    bars back, and no touch happened between that bar and i."""
    n = len(outside)
    idx = np.arange(n)
    last = np.maximum.accumulate(np.where(outside, idx, -1))
    last_before = np.concatenate([[-1], last[:-1]])            # strictly before i
    ct = np.cumsum(touch.astype(np.int64))
    ct_prev = np.concatenate([[0], ct[:-1]])                   # touches in [0, i-1]
    ct_at_last = np.where(last_before >= 0, ct[np.maximum(last_before, 0)], 0)
    return touch & (last_before >= 0) & (idx - last_before <= length) & (ct_prev - ct_at_last == 0)


def signals(data: BBData, p: BBParams) -> tuple[np.ndarray, np.ndarray]:
    """(long signal, short signal) per all-hours bar: the setup's event at that bar's close."""
    def build():
        mid, up, lo = bands_rth(data, p)
        c = data.close
        with np.errstate(invalid="ignore"):
            above, below = c > up, c < lo
            back_up, back_dn = c >= lo, c <= up       # NaN bands -> False
        if p.trigger == "close":
            hi_ev, lo_ev = above & ~_prev(above), below & ~_prev(below)
        elif p.trigger == "close2":
            hi_ev = above & _prev(above) & ~_prev(above, 2)
            lo_ev = below & _prev(below) & ~_prev(below, 2)
        elif p.trigger == "reentry":
            if p.mode != "fade":
                raise ValueError("the re-entry trigger is a fade setup")
            hi_ev, lo_ev = _prev(above) & back_dn, _prev(below) & back_up
        elif p.trigger == "pullback":
            if p.mode != "trend":
                raise ValueError("the pullback trigger is a trend setup")
            with np.errstate(invalid="ignore"):
                tl = (data.low <= mid) & (c > mid)       # long pullback: low reaches the mid, close back above
                ts = (data.high >= mid) & (c < mid)
            hi_ev, lo_ev = _first_pullback(above, tl, p.length), _first_pullback(below, ts, p.length)
        else:
            raise ValueError(f"Unknown trigger {p.trigger!r}")
        if p.mode == "fade":     # (back from) below the lower band -> long, above the upper band -> short
            L, S = lo_ev, hi_ev
        elif p.mode in ("break", "trend"):  # above the upper band (or a pullback in that walk) -> long
            L, S = hi_ev, lo_ev
        else:
            raise ValueError(f"Unknown mode {p.mode!r}")
        return data.to_ah(L, False), data.to_ah(S, False)
    return data.cached(("sig", p.mode, p.trigger, p.length, p.mult, p.band, p.cal_bars), build)


def exit_signals(data: BBData, p: BBParams) -> tuple[np.ndarray, np.ndarray]:
    """(exit a long, exit a short) per all-hours bar, decided at that bar's close."""
    def build():
        n = data.A.n
        if p.exit == "eod":
            f = np.zeros(n, bool)
            return f, f
        mid, up, lo = bands(data, p)
        c = data.A.c
        with np.errstate(invalid="ignore"):
            if p.exit == "mid":   # break / trend: the close falls back through the middle band
                if p.mode == "fade":
                    return c >= mid, c <= mid
                return c <= mid, c >= mid
            if p.exit == "opposite":
                if p.mode == "fade":
                    return c >= up, c <= lo
                return c <= lo, c >= up
        raise ValueError(f"Unknown exit {p.exit!r}")
    return data.cached(("exit", p.mode, p.exit, p.length, p.mult, p.band, p.cal_bars), build)


# ------------------------------------------------------------------------------------------------
# simulation
# ------------------------------------------------------------------------------------------------

def exit_plan(data: BBData, X: np.ndarray, d: int, e: int, stop: float) -> tuple[int, str, float]:
    """(exit bar, reason, raw exit price before slippage) of a position filled at bar e's open."""
    A = data.A
    L = int(data.sess_last_ah[e])
    hits = np.flatnonzero(X[e:L])                    # exit decisions on bars e..L-1 (L flattens instead)
    j0 = e + int(hits[0]) if len(hits) else None
    last_held = j0 if j0 is not None else L
    seg = A.l[e:last_held + 1] <= stop if d > 0 else A.h[e:last_held + 1] >= stop
    if seg.any():
        s = e + int(np.argmax(seg))
        return s, STOP_EXIT, (min(A.o[s], stop) if d > 0 else max(A.o[s], stop))
    if j0 is not None:
        return j0 + 1, SIGNAL_EXIT, A.o[j0 + 1]
    return L, (FORCED if L == A.n - 1 else EOD_EXIT), A.c[L]


def simulate_bb(
    data: BBData,
    cfg,
    *,
    exec_config: ExecutionConfig,
    starting_equity: float,
    entry_delay_bars: int = 0,
    missed_entry_frac: float = 0.0,
    stress_seed: int = 0,
) -> SimResult:
    """Execution-stress knobs (default off): `entry_delay_bars` fills every entry that many bars late at
    that bar's open (same session, a day-session bar before the session's last, else skipped);
    `missed_entry_frac` drops that fraction of fills (the signal is used up, the account stays flat)."""
    p = as_params(cfg)
    A = data.A
    N = A.n
    sigL, sigS = signals(data, p)
    okL, okS = filter_ok(data, p)
    XL, XS = exit_signals(data, p)
    win = data.window(p.last_entry)
    atr = atr_stop(data)
    costs = CostModel.for_symbol(exec_config, p.symbol)
    rng = np.random.default_rng(stress_seed) if missed_entry_frac > 0 else None
    nxt = np.minimum(np.arange(N) + 1, max(N - 1, 0))
    goL, goS = sigL & okL, sigS & okS
    cand = np.flatnonzero((goL | goS) & data.fill_ok & win[nxt])
    rows: list[tuple] = []
    equity = starting_equity
    t_free = 0                       # the next decision bar must be >= t_free
    for k in cand.tolist():
        if k < t_free:
            continue
        d = 1 if goL[k] else -1
        e = k + 1
        if rng is not None and rng.random() < missed_entry_frac:
            continue
        if entry_delay_bars:
            e2 = e + entry_delay_bars
            if e2 >= N or not A.is_rth[e2] or A.session[e2] != A.session[e] or data.last_rth[e2]:
                continue
            e = e2
        base = A.o[e]
        stop = base - d * p.stop_atr * atr[k]
        if not (math.isfinite(stop) and d * (base - stop) > 0):
            continue
        fill_px = costs.fill(base, "buy" if d > 0 else "sell")
        qty = costs.size(equity, fill_px, fill_px - A.price_adj[e])
        if qty <= 0:
            continue
        x, why, raw = exit_plan(data, XL if d > 0 else XS, d, e, stop)
        exit_px = costs.fill(raw, "sell" if d > 0 else "buy", stop=why == STOP_EXIT)
        com = costs.commission(qty)
        realized = d * (exit_px - fill_px) * qty - 2 * com
        rows.append((k, int(data.pos_of[e]), int(data.pos_of[x]), qty, fill_px, exit_px, com, realized,
                     why == FORCED, why, stop, base, d, p.setup, e, x))
        equity += realized
        if why == FORCED:
            break
        t_free = x
    cols = list(zip(*rows)) if rows else [()] * 16
    f_, i64 = (lambda a: np.asarray(a, dtype=float)), (lambda a: np.asarray(a, dtype=np.int64))
    return SimResult(
        trades=[], equity_curve=[],
        signal_idx=i64(cols[0]), entry_idx=i64(cols[1]), exit_idx=i64(cols[2]), quantity=f_(cols[3]),
        entry_px=f_(cols[4]), exit_px=f_(cols[5]), entry_commission=f_(cols[6]), realized_pnl=f_(cols[7]),
        forced_close=np.asarray(cols[8], dtype=bool), exit_reason=np.asarray(cols[9], dtype=object),
        stop_level=f_(cols[10]), entry_base=f_(cols[11]), side=i64(cols[12]),
        setup=np.asarray(cols[13], dtype=object), entry_ah=i64(cols[14]), exit_ah=i64(cols[15]),
        stressed=bool(entry_delay_bars or missed_entry_frac),
    )


def with_values(p: BBParams, **kw) -> BBParams:
    return replace(p, **kw)
