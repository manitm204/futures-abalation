"""Bar-based backtester for the Fibonacci retracement pullback on futures (see config.py for the rules).

Bars, sessions and the day-session view are the Trendline Hedge's (`THData`, `aggregate_all_hours`):
legs, ATR, the EMA and the session VWAP run on ALL-HOURS bars anchored at 18:00 NY; trading happens in
the day session only.

Timing (indices are all-hours bar indices):
  * A leg becomes known at its confirmation bar `conf` (pivot bar + N, or the bar before the session's
    first day-session bar) and its order can be live from `start` = conf + 1 until `end` (the bar before
    the next leg starts; for session legs the session's last day-session bar).
  * Limit trigger: the order is live in bar j (start <= j <= end) when no bar in [start, j-1] traded beyond
    the leg's extreme, j is an entry-window bar, and the trend filter held at bar j-1's close (the
    "decision" bar, signal_idx = j-1). It fills when bar j trades 1 tick through the level, at the better
    of the level and bar j's open.
  * Close trigger: decision at bar k's close (start <= k <= end, the order not cancelled before k): the bar
    touched the level and closed back on the leg's side of it, the trend filter held at k; fill at bar
    k+1's open, which must be an entry-window bar of the same session.
  * Entry window: day-session bars from the session open until LAST_ENTRY_MINUTES before the close.
  * One trade per leg, one position at a time. After an exit at bar x the next decision bar is >= x.
  * Exits, checked bar by bar from the fill bar: stop (live from the fill bar; fills at the worse of the
    bar's open and the stop, with stop slippage); target (limit, needs a 1-tick trade-through, never on a
    limit order's own fill bar; fills at the better of open and target); a bar that hits both is a stop;
    anything open at the session's last day-session bar exits at that close.
Sizing, fills and costs are the futures families' own (CostModel): as many whole contracts as equity
covers at full contract value, $2.50 per contract per side, 1 tick of slippage per side (also on the
limit entry and the target, which is conservative for resting orders).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

import numpy as np
import polars as pl

from src.strategies.fibonacci.config import (
    ATR_PERIOD,
    EMA_LENGTH,
    LAST_ENTRY_MINUTES,
    MIN_LEG_ATR,
    split_anchor,
    split_stop,
    split_target,
)
from src.strategies.linreg_trendlines import pine
from src.strategies.linreg_trendlines.indicators import session_vwap
from src.strategies.trendline_hedge.backtest import (  # noqa: F401  (re-exports)
    EOD_EXIT,
    FORCED,
    STOP_EXIT,
    CostModel,
    SimResult,
    THData,
    aggregate_all_hours,
    scale_variable_costs,
)
from src.utils.config_models import ExecutionConfig

TARGET_EXIT = "target_exit"
LEG_LRU = 6


class FBData(THData):
    """THData plus bar volume (session VWAP) and a small cache of leg tables."""

    def __init__(self, bars: pl.DataFrame) -> None:
        super().__init__(bars)
        self.vol = self._df["volume"].to_numpy().astype(float)
        self._legs: dict = {}
        A = self.A
        # entry-window bar: a day-session bar from the open until LAST_ENTRY_MINUTES before the close
        self.win_base = A.is_rth & (self.from_open >= 0)

    def window(self, last_entry: int) -> np.ndarray:
        return self.cached(("win", last_entry), lambda: self.win_base & (self.to_close > last_entry))


@dataclass(frozen=True)
class FBParams:
    """Free-valued strategy parameters (the config class restricts values to the grid lattice)."""

    symbol: str
    timeframe: str
    anchor_kind: str           # pivot / overnight / prior_rth
    pivot_len: int             # pivot only (0 otherwise)
    level: float
    trigger: str               # limit / close
    trend: str                 # none / ema200 / vwap
    stop_kind: str             # origin / leg / atr
    stop_val: float
    target_kind: str           # swing / ext / r
    target_val: float
    min_leg_atr: float = MIN_LEG_ATR
    ema_len: int = EMA_LENGTH
    last_entry: int = LAST_ENTRY_MINUTES

    @classmethod
    def from_config(cls, cfg) -> "FBParams":
        ak, n = split_anchor(cfg.anchor)
        sk, sv = split_stop(cfg.stop)
        tk, tv = split_target(cfg.target)
        return cls(cfg.symbol, cfg.timeframe, ak, n, float(cfg.level), cfg.trigger, cfg.trend, sk, sv, tk, tv)

    @property
    def anchor(self) -> str:
        return f"pivot{self.pivot_len}" if self.anchor_kind == "pivot" else self.anchor_kind


def as_params(cfg) -> FBParams:
    return cfg if isinstance(cfg, FBParams) else FBParams.from_config(cfg)


# ------------------------------------------------------------------------------------------------
# legs
# ------------------------------------------------------------------------------------------------

@dataclass
class Legs:
    """One row per leg, in time order. d = +1 up-leg (long pullback), -1 down-leg (short pullback).
    ext = the leg's extreme (H of an up-leg), org = its origin (L of an up-leg); pre = the furthest the
    price pulled back from the extreme between the extreme's bar and conf (inclusive): the level must lie
    beyond it (first touch). conf = the bar the leg became known; orders live in [conf + 1, end]."""

    d: np.ndarray
    conf: np.ndarray
    end: np.ndarray
    ext: np.ndarray
    org: np.ndarray
    pre: np.ndarray


def _finish(rows: list[tuple], n_bars: int, ends: list[int] | None = None) -> Legs:
    if not rows:
        z = np.zeros(0)
        return Legs(z.astype(np.int64), z.astype(np.int64), z.astype(np.int64), z, z, z)
    d, conf, ext, org, pre = (np.array(x) for x in zip(*rows))
    if ends is None:                       # a newer leg replaces the old one
        end = np.append(conf[1:], n_bars - 1)
    else:
        end = np.array(ends)
    return Legs(d.astype(np.int64), conf.astype(np.int64), end.astype(np.int64), ext.astype(float),
                org.astype(float), pre.astype(float))


def pivot_legs(h: np.ndarray, l: np.ndarray, atr: np.ndarray, n: int, min_leg_atr: float) -> Legs:
    """Up-leg when an n-bar pivot high confirms at bar t (pivot bar t - n) after the last confirmed pivot
    low b (b < t - n): L = low[b], H = max(high[b..t]); kept only if no low in [b, t] is below L and
    H - L >= min_leg_atr x ATR[t]. Down-legs mirror it. Pivots use the left_strict tie rule. A pivot that
    gives no valid leg leaves the current leg in place."""
    ph = pine.pivots(h, n, n, high=True)
    pl_ = pine.pivots(l, n, n, high=False)
    conf_bars = np.flatnonzero(~np.isnan(ph) | ~np.isnan(pl_))
    last_hi = last_lo = -1
    rows: list[tuple] = []
    for t in conf_bars.tolist():
        b = t - n
        for kind in (1, -1):
            if kind == 1 and not np.isnan(ph[t]):
                last_hi = b
                o = last_lo
                if o < 0 or o >= b:
                    continue
                L = l[o]
                if l[o:t + 1].min() < L:
                    continue
                seg = h[o:t + 1]
                hb = o + int(np.argmax(seg))
                H = seg.max()
                a = atr[t]
                if not (math.isfinite(a) and H - L >= min_leg_atr * a and H > L):
                    continue
                rows.append((1, t, H, L, l[hb:t + 1].min()))
            elif kind == -1 and not np.isnan(pl_[t]):
                last_lo = b
                o = last_hi
                if o < 0 or o >= b:
                    continue
                H = h[o]
                if h[o:t + 1].max() > H:
                    continue
                seg = l[o:t + 1]
                lb = o + int(np.argmin(seg))
                L = seg.min()
                a = atr[t]
                if not (math.isfinite(a) and H - L >= min_leg_atr * a and H > L):
                    continue
                rows.append((-1, t, L, H, h[lb:t + 1].max()))
    # two legs confirmed on the same bar: the later one wins, the earlier one never goes live
    if rows:
        keep = [i for i in range(len(rows)) if i == len(rows) - 1 or rows[i + 1][1] != rows[i][1]]
        rows = [rows[i] for i in keep]
    return _finish(rows, len(h))


def session_legs(data: THData, kind: str, atr: np.ndarray, min_leg_atr: float) -> Legs:
    """overnight: the session's bars before its first day-session bar; prior_rth: the previous session's
    day-session bars. Up-leg if the high's bar is after the low's bar (first occurrences), down-leg if
    before, none if the same bar. A prior_rth leg whose extreme the overnight bars already traded beyond
    is dropped (it extended before it went live). conf = the bar before the session's first day-session
    bar; the leg is live until the session's last day-session bar."""
    A = data.A
    rows, ends = [], []
    starts, lasts = data.rth_ah[data.day_start_idx], data.rth_ah[data.day_end_idx]
    for i in range(len(starts)):
        s0, s1 = int(starts[i]), int(lasts[i])
        if s0 == 0:
            continue
        if kind == "overnight":
            a = s0
            sess = A.session[s0]
            while a > 0 and A.session[a - 1] == sess:
                a -= 1
            if a == s0:
                continue
            lo_i, hi_i = a, s0 - 1
        elif kind == "prior_rth":
            if i == 0:
                continue
            lo_i, hi_i = int(starts[i - 1]), int(lasts[i - 1])
        else:
            raise ValueError(f"Unknown session anchor {kind!r}")
        hs, ls = A.h[lo_i:hi_i + 1], A.l[lo_i:hi_i + 1]
        hb, lb = lo_i + int(np.argmax(hs)), lo_i + int(np.argmin(ls))
        H, L = float(hs.max()), float(ls.min())
        a_ = atr[s0 - 1]
        if hb == lb or not (math.isfinite(a_) and H - L >= min_leg_atr * a_):
            continue
        if hi_i + 1 < s0:   # prior_rth: the overnight already traded beyond the extreme -> the leg is extended
            if (hb > lb and A.h[hi_i + 1:s0].max() > H) or (hb < lb and A.l[hi_i + 1:s0].min() < L):
                continue
        if hb > lb:
            rows.append((1, s0 - 1, H, L, float(A.l[hb:s0].min())))
        else:
            rows.append((-1, s0 - 1, L, H, float(A.h[lb:s0].max())))
        ends.append(s1)
    return _finish(rows, A.n, ends)


def legs_for(data: FBData, p: FBParams) -> Legs:
    key = (p.anchor_kind, p.pivot_len, p.min_leg_atr)
    if key not in data._legs:
        atr = data.cached(("atr", ATR_PERIOD), lambda: pine.atr(data.A.h, data.A.l, data.A.c, ATR_PERIOD))
        if p.anchor_kind == "pivot":
            lg = pivot_legs(data.A.h, data.A.l, atr, p.pivot_len, p.min_leg_atr)
        else:
            lg = session_legs(data, p.anchor_kind, atr, p.min_leg_atr)
        data._legs[key] = lg
        while len(data._legs) > LEG_LRU:
            data._legs.pop(next(iter(data._legs)))
    return data._legs[key]


# ------------------------------------------------------------------------------------------------
# filters
# ------------------------------------------------------------------------------------------------

def trend_ok(data: FBData, p: FBParams) -> tuple[np.ndarray, np.ndarray]:
    """(long allowed, short allowed) per bar, judged at that bar's close."""
    A = data.A
    if p.trend == "none":
        t = np.ones(A.n, bool)
        return t, t
    if p.trend == "ema200":
        ref = data.cached(("ema", p.ema_len), lambda: pine.ema(A.c, p.ema_len))
    elif p.trend == "vwap":
        ref = data.cached(("vwap",), lambda: session_vwap(A.h, A.l, A.c, data.vol, A.session))
    else:
        raise ValueError(f"Unknown trend {p.trend!r}")
    with np.errstate(invalid="ignore"):
        return A.c > ref, A.c < ref


def leg_level(d: int, ext: float, org: float, level: float) -> float:
    return ext - d * level * abs(ext - org)


def stop_price(p: FBParams, d: int, ext: float, org: float, P: float, base: float, atr_k: float) -> float:
    if p.stop_kind == "origin":
        return org
    if p.stop_kind == "leg":
        return P - d * p.stop_val * abs(ext - org)
    if p.stop_kind == "atr":
        return base - d * p.stop_val * atr_k
    raise ValueError(f"Unknown stop {p.stop_kind!r}")


def target_price(p: FBParams, d: int, ext: float, org: float, base: float, stop: float) -> float:
    if p.target_kind == "swing":
        return ext
    if p.target_kind == "ext":
        return ext + d * p.target_val * abs(ext - org)
    if p.target_kind == "r":
        return base + p.target_val * (base - stop)
    raise ValueError(f"Unknown target {p.target_kind!r}")


# ------------------------------------------------------------------------------------------------
# simulation
# ------------------------------------------------------------------------------------------------

def _first(mask: np.ndarray) -> int:
    i = int(np.argmax(mask)) if len(mask) else 0
    return i if len(mask) and mask[i] else -1


def exit_plan(data: FBData, d: int, e: int, stop: float, target: float, tick: float,
              target_from: int) -> tuple[int, str, float]:
    """(exit bar, reason, raw price before slippage) of a position filled at bar e."""
    A = data.A
    L = int(data.sess_last_ah[e])
    lo, hi = A.l[e:L + 1], A.h[e:L + 1]
    js = _first(lo <= stop) if d > 0 else _first(hi >= stop)
    off = target_from - e
    tm = (hi[off:] >= target + tick) if d > 0 else (lo[off:] <= target - tick)
    jt = _first(tm)
    jt = jt + off if jt >= 0 else -1
    if js >= 0 and (jt < 0 or js <= jt):
        s = e + js
        return s, STOP_EXIT, (min(A.o[s], stop) if d > 0 else max(A.o[s], stop))
    if jt >= 0:
        s = e + jt
        return s, TARGET_EXIT, (max(A.o[s], target) if d > 0 else min(A.o[s], target))
    return L, (FORCED if L == A.n - 1 else EOD_EXIT), A.c[L]


def simulate_fb(
    data: FBData,
    cfg,
    *,
    exec_config: ExecutionConfig,
    starting_equity: float,
    entry_delay_bars: int = 0,
    missed_entry_frac: float = 0.0,
    stress_seed: int = 0,
) -> SimResult:
    """Execution-stress knobs (default off): `entry_delay_bars` fills every entry that many bars late at
    that bar's open (a market order; same session, a day-session bar before the session's last, else
    skipped); `missed_entry_frac` drops that fraction of fills (the leg is used up, the account stays flat)."""
    p = as_params(cfg)
    A = data.A
    N = A.n
    lg = legs_for(data, p)
    okL, okS = trend_ok(data, p)
    win = data.window(p.last_entry)
    atr = data.cached(("atr", ATR_PERIOD), lambda: pine.atr(A.h, A.l, A.c, ATR_PERIOD))
    costs = CostModel.for_symbol(exec_config, p.symbol)
    tick = costs.tick
    rng = np.random.default_rng(stress_seed) if missed_entry_frac > 0 else None
    limit = p.trigger == "limit"
    if p.trigger not in ("limit", "close"):
        raise ValueError(f"Unknown trigger {p.trigger!r}")
    rows: list[tuple] = []
    equity = starting_equity
    t_free = 0                       # the next decision bar must be >= t_free
    for i in range(len(lg.d)):
        d, conf, en = int(lg.d[i]), int(lg.conf[i]), int(lg.end[i])
        ext, org, pre = float(lg.ext[i]), float(lg.org[i]), float(lg.pre[i])
        s = conf + 1
        if s > en or en < t_free:
            continue
        P = leg_level(d, ext, org, p.level)
        if (d > 0 and not pre > P) or (d < 0 and not pre < P):
            continue
        hs, ls = A.h[s:en + 1], A.l[s:en + 1]
        xe = _first(hs > ext) if d > 0 else _first(ls < ext)
        last_live = en if xe < 0 else s + xe            # the bar that extends the leg is still live
        ok = okL if d > 0 else okS
        if limit:
            j0 = max(s, t_free + 1)
            if j0 > last_live:
                continue
            j = np.arange(j0, last_live + 1)
            touch = (A.l[j] <= P - tick) if d > 0 else (A.h[j] >= P + tick)
            m = touch & win[j] & ok[j - 1]
            f = _first(m)
            if f < 0:
                continue
            e = int(j[f])
            k = e - 1
            base = min(A.o[e], P) if d > 0 else max(A.o[e], P)
        else:
            k0 = max(s, t_free)
            if k0 > last_live:
                continue
            kk = np.arange(k0, last_live + 1)
            with np.errstate(invalid="ignore"):
                touch = ((A.l[kk] <= P) & (A.c[kk] > P)) if d > 0 else ((A.h[kk] >= P) & (A.c[kk] < P))
            nx = np.minimum(kk + 1, N - 1)
            m = touch & ok[kk] & data.fill_ok[kk] & win[nx]
            f = _first(m)
            if f < 0:
                continue
            k = int(kk[f])
            e = k + 1
            base = A.o[e]
        if rng is not None and rng.random() < missed_entry_frac:
            continue
        limit_fill = limit
        if entry_delay_bars:
            e2 = e + entry_delay_bars
            if e2 >= N or not A.is_rth[e2] or A.session[e2] != A.session[e] or data.last_rth[e2]:
                continue
            e, base, limit_fill = e2, A.o[e2], False
        stop = stop_price(p, d, ext, org, P, base, atr[k])
        if not (math.isfinite(stop) and d * (base - stop) > 0):
            continue
        target = target_price(p, d, ext, org, base, stop)
        if not (math.isfinite(target) and d * (target - base) > 0):
            continue
        fill_px = costs.fill(base, "buy" if d > 0 else "sell")
        qty = costs.size(equity, fill_px, fill_px - A.price_adj[e])
        if qty <= 0:
            continue
        x, why, raw = exit_plan(data, d, e, stop, target, tick, e + 1 if limit_fill else e)
        exit_px = costs.fill(raw, "sell" if d > 0 else "buy", stop=why == STOP_EXIT)
        com = costs.commission(qty)
        realized = d * (exit_px - fill_px) * qty - 2 * com
        rows.append((k, int(data.pos_of[e]), int(data.pos_of[x]), qty, fill_px, exit_px, com, realized,
                     why == FORCED, why, stop, base, d, p.anchor, e, x, target, P))
        equity += realized
        if why == FORCED:
            break
        t_free = x
    cols = list(zip(*rows)) if rows else [()] * 18
    f_, i64 = (lambda a: np.asarray(a, dtype=float)), (lambda a: np.asarray(a, dtype=np.int64))
    sim = SimResult(
        trades=[], equity_curve=[],
        signal_idx=i64(cols[0]), entry_idx=i64(cols[1]), exit_idx=i64(cols[2]), quantity=f_(cols[3]),
        entry_px=f_(cols[4]), exit_px=f_(cols[5]), entry_commission=f_(cols[6]), realized_pnl=f_(cols[7]),
        forced_close=np.asarray(cols[8], dtype=bool), exit_reason=np.asarray(cols[9], dtype=object),
        stop_level=f_(cols[10]), entry_base=f_(cols[11]), side=i64(cols[12]),
        setup=np.asarray(cols[13], dtype=object), entry_ah=i64(cols[14]), exit_ah=i64(cols[15]),
        stressed=bool(entry_delay_bars or missed_entry_frac),
    )
    sim.target_level = f_(cols[16])
    sim.entry_level = f_(cols[17])
    return sim


def with_values(p: FBParams, **kw) -> FBParams:
    return replace(p, **kw)
