"""Backtester for the value-area "80% rule" on futures (see config.py for the rules).

Bars, sessions and the day-session view are the Trendline Hedge's (`THData`, `aggregate_all_hours`), so this
family plugs into the same funnel, mark-to-market and random-entry code as Bollinger / Fibonacci. The entry
bars are 1-MINUTE bars: the profile needs them, and acceptance, stops and targets are judged on them.

v2 (2026-12-11) adds, all defaulting to v1 behaviour: `side_mode` (both / long only / short only), `open_dist`
(the open within / beyond `open_dist_f` x the value-area width outside value) and the target `beyond` (the far
edge + `target_f` x the width).

Per session (index t over sessions that have day-session bars; positions are day-session bar indices):
  * levels[t]   : the value area / POC of session t's own day-session bars (vol / tpo / range control)
  * session t trades off levels[t - 1] (the previous session with day-session bars), and only if those exist
    (the shared warm-up: the range control's CAL_SESSIONS width calibration) and t is not the first session
    after a contract roll (price_adjustment changed between t - 1's last and t's first day-session bar).

Timing (all-hours indices; TH conventions):
  * The decision bar k is the last 1-minute bar of the accepting bracket; fill at bar k + 1's open, which must
    be a day-session bar of the same session; k must close no later than `window` minutes after the open.
  * Stop / target live inside every bar from the fill bar; a bar that touches both is a stop. The target is a
    resting limit: it needs a 1-tick trade-through and fills at the better of the bar's open and the target.
  * Invalidation (optional): decided at the close of a 30-minute bracket's last bar j (e <= j < the session's
    last bar), filled at bar j + 1's open; a stop / target inside bars e..j comes first.
  * Anything open at the session's last day-session bar exits at that close. At most one trade per session.
Sizing, fills and costs are the futures families' own (CostModel): as many whole contracts as equity covers at
full contract value, $2.50 per contract per side, 1 tick of slippage per side.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

import numpy as np

from src.data.futures import contract_spec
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
from src.strategies.value_area.config import (
    CAL_SESSIONS,
    INVALIDATE_MINUTES,
    OPEN_DIST_F,
    SKIP_ROLL,
    TARGET_F,
    TPO_MINUTES,
    split_accept,
    split_stop,
)
from src.utils.config_models import ExecutionConfig

TARGET_EXIT = "target_exit"
ROUND = 6          # volume profile values are rounded to this many decimals (ties are then exact)
_TOL = 1e-12


class VAData(THData):
    """THData plus per-session day-session summaries of 1-minute bars."""

    def __init__(self, bars) -> None:
        super().__init__(bars)
        if self.tf_minutes != 1:
            raise ValueError(f"the value-area engine needs 1-minute bars, got {self.tf_minutes}-minute bars")
        self.volume = self._df["volume"].to_numpy().astype(float)[self.rth_ah]
        self.fo = self.from_open[self.rth_ah]             # minutes from the session open (bar open), per position
        s0, s1 = self.day_start_idx, self.day_end_idx
        self.n_sess = len(s0)
        self.s_open = self.open[s0] if self.n_sess else np.array([])
        self.s_close = self.close[s1] if self.n_sess else np.array([])
        self.s_high = np.maximum.reduceat(self.high, s0) if self.n_sess else np.array([])
        self.s_low = np.minimum.reduceat(self.low, s0) if self.n_sess else np.array([])
        roll = np.zeros(self.n_sess, bool)
        if self.n_sess > 1:
            roll[1:] = self.price_adj[s0[1:]] != self.price_adj[s1[:-1]]
        self.roll_before = roll

    def bracket_last(self, minutes: int) -> np.ndarray:
        """Per position: the last 1-minute bar of its `minutes` bracket (counted from the session open)."""
        def build():
            b = self.fo // minutes
            out = np.ones(self.n, bool)
            if self.n > 1:
                out[:-1] = (b[1:] != b[:-1]) | (self.sess[1:] != self.sess[:-1])
            return out
        return self.cached(("blast", minutes), build)


@dataclass(frozen=True)
class VAParams:
    """Free-valued strategy parameters (the config class restricts values to the grid lattice)."""

    symbol: str
    timeframe: str
    profile: str               # vol / tpo / range
    va_pct: float
    accept_m: int              # bracket minutes
    accept_n: int              # consecutive bracket closes inside
    window: int                # the decision bar closes at most this many minutes after the open
    open_loc: str              # any / in_range / gap
    prior_close: str           # any / inside
    target: str                # poc / far / eod
    stop_kind: str             # ext / va
    stop_f: float              # x the value-area width (beyond the extreme for ext; from the entry for va)
    invalidate: bool
    side_mode: str = "both"    # v2: both / long / short
    open_dist: str = "any"     # v2: any / near (open <= open_dist_f x W outside value) / far (> open_dist_f x W)
    open_dist_f: float = OPEN_DIST_F
    target_f: float = TARGET_F # v2 target "beyond": the far edge + target_f x W
    inval_m: int = INVALIDATE_MINUTES
    tpo_m: int = TPO_MINUTES
    cal_sessions: int = CAL_SESSIONS

    @classmethod
    def from_config(cls, cfg) -> "VAParams":
        m, n = split_accept(cfg.accept)
        sk, sf = split_stop(cfg.stop)
        return cls(cfg.symbol, cfg.timeframe, cfg.profile, float(cfg.va), m, n, int(cfg.window),
                   getattr(cfg, "open_loc", "any"), getattr(cfg, "prior_close", "any"), cfg.target, sk, sf,
                   cfg.invalidate == "on", side_mode=getattr(cfg, "side", "both"),
                   open_dist=getattr(cfg, "open_dist", "any"))

    @property
    def tick(self) -> float:
        return contract_spec(self.symbol).tick_size

    @property
    def setup(self) -> str:
        return f"{self.accept_n}x{self.accept_m}m" if self.accept_n > 1 else f"{self.accept_m}m"


def as_params(cfg) -> VAParams:
    return cfg if isinstance(cfg, VAParams) else VAParams.from_config(cfg)


# ------------------------------------------------------------------------------------------------
# profiles
# ------------------------------------------------------------------------------------------------

def session_profile(lo_t: np.ndarray, hi_t: np.ndarray, w: np.ndarray) -> tuple[int, np.ndarray]:
    """(base tick, profile) with each item's weight w spread evenly over ticks lo_t..hi_t (inclusive)."""
    base = int(lo_t.min())
    size = int(hi_t.max()) - base + 1
    per = w / (hi_t - lo_t + 1)
    diff = np.zeros(size + 1)
    np.add.at(diff, lo_t - base, per)
    np.add.at(diff, hi_t - base + 1, -per)
    prof = np.round(np.cumsum(diff)[:size], ROUND)
    prof[prof < 0] = 0.0
    return base, prof


def poc_index(prof: np.ndarray) -> int:
    """The bin with the most weight; ties -> nearest the middle of the range, then the lower bin."""
    mx = prof.max()
    cand = np.flatnonzero(prof == mx)
    mid = (len(prof) - 1) / 2.0
    return int(cand[np.argmin(np.abs(cand - mid))])   # argmin returns the first (lower) of equal distances


def expansion(prof: np.ndarray, poc: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Value-area growth from the POC: after each step, (lowest bin, highest bin, share of the total inside).
    Each step adds the larger of the next bin above / below (both on a tie)."""
    total = float(prof.sum())
    size = len(prof)
    lo = hi = poc
    acc = float(prof[poc])
    L, H, C = [lo], [hi], [acc / total if total > 0 else 1.0]
    while lo > 0 or hi < size - 1:
        up = float(prof[hi + 1]) if hi < size - 1 else -1.0
        dn = float(prof[lo - 1]) if lo > 0 else -1.0
        if up > dn:
            hi += 1
            acc += up
        elif dn > up:
            lo -= 1
            acc += dn
        else:
            hi += 1
            lo -= 1
            acc += up + dn
        L.append(lo)
        H.append(hi)
        C.append(acc / total if total > 0 else 1.0)
    return np.asarray(L), np.asarray(H), np.asarray(C)


def profile_core(data: VAData, kind: str, tick: float) -> list:
    """Per session: (base tick, POC index, expansion lows, highs, cumulative shares, total weight)."""
    def build():
        out = []
        lo_all = np.rint(data.low / tick).astype(np.int64)
        hi_all = np.rint(data.high / tick).astype(np.int64)
        for a, b in zip(data.day_start_idx.tolist(), data.day_end_idx.tolist()):
            lo_t, hi_t = lo_all[a:b + 1], hi_all[a:b + 1]
            if kind == "vol":
                w = data.volume[a:b + 1]
            elif kind == "tpo":
                br = data.fo[a:b + 1] // TPO_MINUTES
                starts = np.flatnonzero(np.r_[True, br[1:] != br[:-1]])
                lo_t = np.minimum.reduceat(lo_t, starts)
                hi_t = np.maximum.reduceat(hi_t, starts)
                w = np.ones(len(starts))
            else:
                raise ValueError(f"Unknown profile {kind!r}")
            base, prof = session_profile(lo_t, hi_t, w)
            tot = float(prof.sum())
            if not tot > 0:
                out.append(None)
                continue
            poc = poc_index(prof)
            L, H, C = expansion(prof, poc)
            out.append((base, poc, L, H, C, tot))
        return out
    return data.cached(("core", kind, tick), build)


def _va_from_core(core: list, va_pct: float, tick: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    n = len(core)
    vah, val, poc = np.full(n, np.nan), np.full(n, np.nan), np.full(n, np.nan)
    for t, x in enumerate(core):
        if x is None:
            continue
        base, pi, L, H, C, _ = x
        i = min(int(np.searchsorted(C, va_pct - _TOL)), len(C) - 1)
        vah[t], val[t], poc[t] = (base + H[i]) * tick, (base + L[i]) * tick, (base + pi) * tick
    return vah, val, poc


def rolling_median_full(x: np.ndarray, n: int) -> np.ndarray:
    """Median of the last n values (this one included); NaN unless all n are finite."""
    out = np.full(len(x), np.nan)
    for t in range(n - 1, len(x)):
        w = x[t - n + 1:t + 1]
        if np.isfinite(w).all():
            out[t] = float(np.median(w))
    return out


def levels(data: VAData, p: VAParams) -> dict:
    """Per session: the value area of that session's own day-session bars (vah, val, poc), `ok` (the shared
    warm-up: the range control's width calibration exists for this va_pct) and the session's high / low."""
    tick = p.tick

    def build():
        v_hi, v_lo, _ = _va_from_core(profile_core(data, "vol", tick), p.va_pct, tick)
        rng = data.s_high - data.s_low
        with np.errstate(invalid="ignore", divide="ignore"):
            ratio = np.where(rng > 0, (v_hi - v_lo) / rng, np.nan)
        c = rolling_median_full(ratio, p.cal_sessions)
        if p.profile == "range":
            mid = (data.s_high + data.s_low) / 2.0
            half = c * rng / 2.0
            vah, val, poc = mid + half, mid - half, mid.copy()
        else:
            vah, val, poc = _va_from_core(profile_core(data, p.profile, tick), p.va_pct, tick)
        ok = np.isfinite(c) & np.isfinite(vah) & np.isfinite(val) & np.isfinite(poc)
        return {"vah": vah, "val": val, "poc": poc, "ok": ok, "c": c}
    return data.cached(("levels", p.profile, round(p.va_pct, 9), p.cal_sessions, tick), build)


def setups(data: VAData, p: VAParams) -> dict:
    """Per session t: side (+1 long setup, -1 short, 0 none) from the open vs levels[t - 1], and those levels."""
    def build():
        lv = levels(data, p)
        n = data.n_sess
        side = np.zeros(n, np.int64)
        vah, val, poc = np.full(n, np.nan), np.full(n, np.nan), np.full(n, np.nan)
        if n > 1:
            vah[1:], val[1:], poc[1:] = lv["vah"][:-1], lv["val"][:-1], lv["poc"][:-1]
            ok = np.zeros(n, bool)
            ok[1:] = lv["ok"][:-1]
            if SKIP_ROLL:
                ok &= ~data.roll_before
            o = data.s_open
            ph, pl_ = np.full(n, np.nan), np.full(n, np.nan)
            pc = np.full(n, np.nan)
            ph[1:], pl_[1:], pc[1:] = data.s_high[:-1], data.s_low[:-1], data.s_close[:-1]
            with np.errstate(invalid="ignore"):
                lng = ok & (o < val)
                sht = ok & (o > vah)
                if p.open_loc == "in_range":
                    lng &= o >= pl_
                    sht &= o <= ph
                elif p.open_loc == "gap":
                    lng &= o < pl_
                    sht &= o > ph
                elif p.open_loc != "any":
                    raise ValueError(f"Unknown open_loc {p.open_loc!r}")
                if p.prior_close == "inside":
                    ins = (pc >= val) & (pc <= vah)
                    lng &= ins
                    sht &= ins
                elif p.prior_close != "any":
                    raise ValueError(f"Unknown prior_close {p.prior_close!r}")
                if p.open_dist != "any":       # v2: how far outside value the open is, in value-area widths
                    lim = p.open_dist_f * (vah - val)
                    dl, ds = val - o, o - vah
                    if p.open_dist == "near":
                        lng &= dl <= lim
                        sht &= ds <= lim
                    elif p.open_dist == "far":
                        lng &= dl > lim
                        sht &= ds > lim
                    else:
                        raise ValueError(f"Unknown open_dist {p.open_dist!r}")
                if p.side_mode == "long":
                    sht[:] = False
                elif p.side_mode == "short":
                    lng[:] = False
                elif p.side_mode != "both":
                    raise ValueError(f"Unknown side_mode {p.side_mode!r}")
            side[lng] = 1
            side[sht] = -1
        return {"side": side, "vah": vah, "val": val, "poc": poc}
    return data.cached(("setups", p.profile, round(p.va_pct, 9), p.cal_sessions, p.open_loc, p.prior_close, p.tick,
                        p.side_mode, p.open_dist, round(p.open_dist_f, 9)), build)


def acceptance(data: VAData, p: VAParams, t: int, d: int, vah: float, val: float) -> int:
    """Day-session position of the FIRST accepting bracket's last bar in session t, or -1."""
    a, b = int(data.day_start_idx[t]), int(data.day_end_idx[t])
    last = np.flatnonzero(data.bracket_last(p.accept_m)[a:b + 1]) + a
    c = data.close[last]
    ins = (c >= val) & (c <= vah)
    if p.accept_n > 1:
        run = np.zeros(len(ins), np.int64)
        k = 0
        for i, x in enumerate(ins.tolist()):
            k = k + 1 if x else 0
            run[i] = k
        ev = run >= p.accept_n
    else:
        ev = ins
    j = np.flatnonzero(ev)
    return int(last[j[0]]) if len(j) else -1


def target_price(p: VAParams, d: int, vah: float, val: float, poc: float) -> float:
    if p.target == "poc":
        return poc
    if p.target == "far":
        return vah if d > 0 else val
    if p.target == "beyond":
        return vah + p.target_f * (vah - val) if d > 0 else val - p.target_f * (vah - val)
    if p.target == "eod":
        return math.nan
    raise ValueError(f"Unknown target {p.target!r}")


def stop_price(data: VAData, p: VAParams, d: int, t: int, k: int, base: float, width: float) -> float:
    """k: the decision bar (day-session position)."""
    if p.stop_kind == "ext":
        a = int(data.day_start_idx[t])
        ext = data.low[a:k + 1].min() if d > 0 else data.high[a:k + 1].max()
        return ext - d * (p.stop_f * width + p.tick)
    if p.stop_kind == "va":
        return base - d * p.stop_f * width
    raise ValueError(f"Unknown stop {p.stop_kind!r}")


# ------------------------------------------------------------------------------------------------
# simulation
# ------------------------------------------------------------------------------------------------

def _first(mask: np.ndarray) -> int:
    i = int(np.argmax(mask)) if len(mask) else 0
    return i if len(mask) and mask[i] else -1


def exit_plan(data: VAData, p: VAParams, d: int, e: int, stop: float, target: float,
              vah: float, val: float) -> tuple[int, str, float]:
    """(exit bar, reason, raw exit price before slippage) of a position filled at all-hours bar e's open."""
    A = data.A
    L = int(data.sess_last_ah[e])
    jx = -1
    if p.invalidate:
        blast = data.bracket_last(p.inval_m)
        pos = data.pos_of[e:L]                                  # decision bars e..L-1 (all day-session)
        c = A.c[e:L]
        bad = (c < val) if d > 0 else (c > vah)
        jj = _first(blast[pos] & bad)
        jx = e + jj if jj >= 0 else -1
    end = jx if jx >= 0 else L
    lo, hi = A.l[e:end + 1], A.h[e:end + 1]
    js = _first(lo <= stop) if d > 0 else _first(hi >= stop)
    jt = -1
    if math.isfinite(target):
        tk = p.tick
        jt = _first(hi >= target + tk) if d > 0 else _first(lo <= target - tk)
    if js >= 0 and (jt < 0 or js <= jt):
        s = e + js
        return s, STOP_EXIT, (min(A.o[s], stop) if d > 0 else max(A.o[s], stop))
    if jt >= 0:
        s = e + jt
        return s, TARGET_EXIT, (max(A.o[s], target) if d > 0 else min(A.o[s], target))
    if jx >= 0:
        return jx + 1, SIGNAL_EXIT, A.o[jx + 1]
    return L, (FORCED if L == A.n - 1 else EOD_EXIT), A.c[L]


def simulate_va(
    data: VAData,
    cfg,
    *,
    exec_config: ExecutionConfig,
    starting_equity: float,
    entry_delay_bars: int = 0,
    missed_entry_frac: float = 0.0,
    stress_seed: int = 0,
) -> SimResult:
    """Execution-stress knobs (default off): `entry_delay_bars` fills every entry that many bars late at that
    bar's open (same session, a day-session bar before the session's last, else skipped); `missed_entry_frac`
    drops that fraction of fills (the session's setup is used up, the account stays flat)."""
    p = as_params(cfg)
    A = data.A
    N = A.n
    st = setups(data, p)
    costs = CostModel.for_symbol(exec_config, p.symbol)
    rng = np.random.default_rng(stress_seed) if missed_entry_frac > 0 else None
    rows: list[tuple] = []
    equity = starting_equity
    for t in np.flatnonzero(st["side"]).tolist():
        d = int(st["side"][t])
        vah, val, poc = float(st["vah"][t]), float(st["val"][t]), float(st["poc"][t])
        k = acceptance(data, p, t, d, vah, val)
        if k < 0:
            continue
        if data.fo[k] + data.tf_minutes > p.window:
            continue
        k_ah = int(data.rth_ah[k])
        if not data.fill_ok[k_ah]:
            continue
        e = k_ah + 1
        if rng is not None and rng.random() < missed_entry_frac:
            continue
        if entry_delay_bars:
            e2 = e + entry_delay_bars
            if e2 >= N or not A.is_rth[e2] or A.session[e2] != A.session[e] or data.last_rth[e2]:
                continue
            e = e2
        base = A.o[e]
        width = vah - val
        target = target_price(p, d, vah, val, poc)
        if math.isfinite(target) and not d * (target - base) > 0:
            continue
        stop = stop_price(data, p, d, t, k, base, width)
        if not (math.isfinite(stop) and d * (base - stop) > 0):
            continue
        fill_px = costs.fill(base, "buy" if d > 0 else "sell")
        qty = costs.size(equity, fill_px, fill_px - A.price_adj[e])
        if qty <= 0:
            continue
        x, why, raw = exit_plan(data, p, d, e, stop, target, vah, val)
        exit_px = costs.fill(raw, "sell" if d > 0 else "buy", stop=why == STOP_EXIT)
        com = costs.commission(qty)
        realized = d * (exit_px - fill_px) * qty - 2 * com
        rows.append((k_ah, int(data.pos_of[e]), int(data.pos_of[x]), qty, fill_px, exit_px, com, realized,
                     why == FORCED, why, stop, base, d, p.setup, e, x, target, t))
        equity += realized
        if why == FORCED:
            break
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
    sim.session_idx = i64(cols[17])
    return sim


def with_values(p: VAParams, **kw) -> VAParams:
    return replace(p, **kw)
