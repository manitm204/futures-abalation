"""Backtester for fading the opening gap on futures (see config.py for the rules).

Bars, sessions and the day-session view are the Trendline Hedge's (`THData`, `aggregate_all_hours`), as in the
value-area family this folder was cloned from, so it plugs into the same funnel, mark-to-market and random-entry
code. The entry bars are 1-MINUTE bars (entries, stops, targets and the time exit are judged on them).

Per session (index t over sessions that have day-session bars; positions are day-session bar indices):
  * session t trades off session t - 1 (prior close, high, low) and the ATR of sessions t - 14 .. t - 1, only
    if that ATR exists and t is not the first session after a contract roll (price_adjustment changed between
    t - 1's last and t's first day-session bar).

Timing (all-hours indices; TH conventions):
  * The decision bar k closes, the fill is at bar k + 1's open, which must be a day-session bar of the same
    session; a fill at or after the time exit is skipped.
  * Stop / target live inside every bar from the fill bar; a bar that touches both is a stop. The target is a
    resting limit: it needs a 1-tick trade-through and fills at the better of the bar's open and the target.
  * Time exit: market at the open of the first day-session bar at or after `exit_min` minutes after the open; a
    stop / target inside the bars before comes first. Without a time exit (or on an early close that ends first)
    everything exits at the session's last day-session close. At most one trade per session.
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
from src.strategies.gap_fade.config import (
    ACT_F,
    ATR_LEN,
    BRK_WINDOW,
    ON_F,
    SKIP_ROLL,
    TRAIL_ATR,
    V2_SETUPS,
    V2_WARMUP,
    VOL_LEN,
    VOL_RATIO,
    split_entry,
    split_exit,
    split_gap_max,
    split_stop,
    split_target,
)
from src.utils.config_models import ExecutionConfig

TARGET_EXIT = "target_exit"
TIME_EXIT = "time_exit"
ANCHOR_PLANS = ("full", "half", "p50", "be50")   # v2 plans whose levels are fractions of R = fill-to-anchor distance


class GFData(THData):
    """THData plus per-session day-session summaries of 1-minute bars and the session ATR."""

    def __init__(self, bars) -> None:
        super().__init__(bars)
        if self.tf_minutes != 1:
            raise ValueError(f"the gap-fade engine needs 1-minute bars, got {self.tf_minutes}-minute bars")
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

    def atr(self, n: int = ATR_LEN) -> np.ndarray:
        """Per session t: the mean true range of sessions t - n .. t - 1 (NaN until n true ranges exist)."""
        def build():
            m = self.n_sess
            tr = np.full(m, np.nan)
            if m > 1:
                pc = self.s_close[:-1]
                tr[1:] = np.maximum(self.s_high[1:], pc) - np.minimum(self.s_low[1:], pc)
            out = np.full(m, np.nan)
            trl = tr.tolist()
            for t in range(n + 1, m):        # plain left-to-right sums: no drift at the gap-size boundaries
                out[t] = sum(trl[t - n:t]) / n
            return out
        return self.cached(("atr", n), build)

    def overnight(self) -> tuple[np.ndarray, np.ndarray]:
        """Per session t: the high / low of its all-hours bars before the first day-session bar (NaN if none)."""
        def build():
            A = self.A
            hi, lo = np.full(self.n_sess, np.nan), np.full(self.n_sess, np.nan)
            for t in range(self.n_sess):
                f = int(self.rth_ah[self.day_start_idx[t]])
                s0 = int(np.searchsorted(A.session, A.session[f], side="left"))
                m = ~A.is_rth[s0:f]
                if m.any():
                    hi[t], lo[t] = A.h[s0:f][m].max(), A.l[s0:f][m].min()
            return hi, lo
        return self.cached(("overnight",), build)

    @property
    def weekday(self) -> np.ndarray:
        """Per session: Monday = 0 .. Sunday = 6."""
        return (self.days.astype("datetime64[D]").astype(np.int64) + 3) % 7


@dataclass(frozen=True)
class GFParams:
    """Free-valued strategy parameters (the config class restricts values to the grid lattice)."""

    symbol: str
    timeframe: str
    anchor: str                # pc / mid
    gap_min: float             # x ATR
    gap_max: float             # x ATR (inf = no cap)
    gap_loc: str               # any / inside / outside
    entry_kind: str            # open / conf / brk
    entry_m: int               # bracket (conf) / opening-range (brk) minutes; 1 for open
    fill_f: float              # share of the gap the target fills (NaN = no target)
    stop_kind: str             # ext / atr
    stop_f: float              # x ATR (beyond the extreme for ext; from the fill for atr)
    exit_min: int | None       # time exit, minutes after the open (None = session close)
    side_mode: str = "both"    # both / long / short
    brk_window: int = BRK_WINDOW
    atr_len: int = ATR_LEN
    # ---- v2 (defaults = v1 behaviour) ----
    plan: str = "v1"           # v1 / full / half / none / p50 / be50 / trail (v2: targets are fractions of R)
    filter_kind: str = "none"  # none / no_mon / with / against / on_ext / on_in / vol_hi / vol_lo
    act_f: float = ACT_F       # p50 / be50 / trail activation, x R
    trail_atr: float = TRAIL_ATR
    on_f: float = ON_F
    vol_len: int = VOL_LEN
    vol_ratio: float = VOL_RATIO
    warmup: int = 0            # sessions before any trade (v2: the slow ATR's warm-up, shared by every config)

    @classmethod
    def from_config(cls, cfg) -> "GFParams":
        if hasattr(cfg, "plan") and not hasattr(cfg, "setup"):     # v2 with explicit axes (RTY / YM)
            ek, em = split_entry(cfg.entry)
            sk, sf = split_stop(cfg.stop)
            fill = {"full": 1.0, "half": 0.5, "none": float("nan"), "p50": 1.0, "be50": 1.0,
                    "trail": float("nan")}[cfg.plan]
            return cls(cfg.symbol, cfg.timeframe, cfg.anchor, float(cfg.gap_min), float("inf"), cfg.gap_loc, ek, em,
                       fill, sk, sf, split_exit(cfg.exit), side_mode=cfg.side, plan=cfg.plan,
                       filter_kind=cfg.filter, warmup=V2_WARMUP)
        if hasattr(cfg, "plan"):
            anchor, loc, entry, base_stop = V2_SETUPS[cfg.setup]
            ek, em = split_entry(entry)
            sk, sf = ("gap", 1.0) if cfg.stop == "gap1" else split_stop(base_stop)
            fill = {"full": 1.0, "half": 0.5, "none": float("nan"), "p50": 1.0, "be50": 1.0,
                    "trail": float("nan")}[cfg.plan]
            return cls(cfg.symbol, cfg.timeframe, anchor, float(cfg.gap_min), float("inf"), loc, ek, em, fill, sk,
                       sf, split_exit(cfg.exit), side_mode=cfg.side, plan=cfg.plan, filter_kind=cfg.filter,
                       warmup=V2_WARMUP)
        ek, em = split_entry(cfg.entry)
        sk, sf = split_stop(cfg.stop)
        return cls(cfg.symbol, cfg.timeframe, cfg.anchor, float(cfg.gap_min), split_gap_max(cfg.gap_max),
                   cfg.gap_loc, ek, em, split_target(cfg.target), sk, sf, split_exit(cfg.exit),
                   side_mode=cfg.side)

    @property
    def tick(self) -> float:
        return contract_spec(self.symbol).tick_size

    @property
    def setup(self) -> str:
        return "open" if self.entry_kind == "open" else f"{self.entry_kind}{self.entry_m}"

    @property
    def is_v2(self) -> bool:
        return self.plan != "v1"


def as_params(cfg) -> GFParams:
    return cfg if isinstance(cfg, GFParams) else GFParams.from_config(cfg)


# ------------------------------------------------------------------------------------------------
# setups
# ------------------------------------------------------------------------------------------------

def setups(data: GFData, p: GFParams) -> dict:
    """Per session t: the fade side (+1 long after a gap down, -1 short after a gap up, 0 none), the anchor,
    the gap |G| and the ATR."""
    def build():
        n = data.n_sess
        side = np.zeros(n, np.int64)
        anchor, gap, atr = np.full(n, np.nan), np.full(n, np.nan), data.atr(p.atr_len)
        if n > 1:
            o = data.s_open
            ph, pl_ = np.full(n, np.nan), np.full(n, np.nan)
            ph[1:], pl_[1:] = data.s_high[:-1], data.s_low[:-1]
            if p.anchor == "pc":
                anchor[1:] = data.s_close[:-1]
            elif p.anchor == "mid":
                anchor[1:] = (data.s_high[:-1] + data.s_low[:-1]) / 2.0
            else:
                raise ValueError(f"Unknown anchor {p.anchor!r}")
            g = o - anchor
            gap[:] = np.abs(g)
            ok = np.isfinite(atr) & (atr > 0) & np.isfinite(g) & (g != 0)
            if SKIP_ROLL:
                ok &= ~data.roll_before
            if p.warmup:
                slow = data.atr(p.vol_len)
                ok &= np.isfinite(slow) & (np.arange(n) >= p.warmup)
                ok &= _filter_mask(data, p, g, atr, slow)
            with np.errstate(invalid="ignore", divide="ignore"):
                size = gap / atr
                ok &= (size >= p.gap_min - 1e-12) & (size <= p.gap_max + 1e-12)
                if p.gap_loc == "inside":
                    ok &= (o >= pl_) & (o <= ph)
                elif p.gap_loc == "outside":
                    ok &= (o > ph) | (o < pl_)
                elif p.gap_loc != "any":
                    raise ValueError(f"Unknown gap_loc {p.gap_loc!r}")
            lng = ok & (g < 0)
            sht = ok & (g > 0)
            if p.side_mode == "long":
                sht[:] = False
            elif p.side_mode == "short":
                lng[:] = False
            elif p.side_mode != "both":
                raise ValueError(f"Unknown side_mode {p.side_mode!r}")
            side[lng] = 1
            side[sht] = -1
        return {"side": side, "anchor": anchor, "gap": gap, "atr": atr}
    return data.cached(("setups", p.anchor, round(p.gap_min, 9), round(p.gap_max, 9) if math.isfinite(p.gap_max)
                        else "inf", p.gap_loc, p.side_mode, p.atr_len, p.warmup, p.filter_kind, round(p.on_f, 9),
                        p.vol_len, round(p.vol_ratio, 9)), build)


def _filter_mask(data: GFData, p: GFParams, g: np.ndarray, atr: np.ndarray, slow: np.ndarray) -> np.ndarray:
    """v2 filter per session (g = open - anchor; sessions without the needed inputs fail every filter but none)."""
    n = data.n_sess
    f = p.filter_kind
    if f == "none":
        return np.ones(n, bool)
    if f == "no_mon":
        return data.weekday != 0
    if f in ("with", "against"):
        mv = np.full(n, np.nan)
        mv[1:] = data.s_close[:-1] - data.s_open[:-1]          # the previous day session's open-to-close move
        same = np.sign(mv) == np.sign(g)
        return (same if f == "with" else (np.sign(mv) == -np.sign(g))) & (mv != 0)
    if f in ("on_ext", "on_in"):
        hi, lo = data.overnight()
        rng = hi - lo
        o = data.s_open
        with np.errstate(invalid="ignore"):
            ext = np.where(g > 0, o >= hi - p.on_f * rng, o <= lo + p.on_f * rng) & (rng > 0)
            have = np.isfinite(rng) & (rng > 0)
        return ext if f == "on_ext" else (have & ~ext)
    if f in ("vol_hi", "vol_lo"):
        with np.errstate(invalid="ignore"):
            hiv = atr > p.vol_ratio * slow
        return hiv if f == "vol_hi" else (np.isfinite(slow) & ~hiv)
    raise ValueError(f"Unknown filter {f!r}")


def decision(data: GFData, p: GFParams, t: int, d: int) -> int:
    """Day-session position of the entry decision bar in session t, or -1."""
    a, b = int(data.day_start_idx[t]), int(data.day_end_idx[t])
    fo = data.fo[a:b + 1]
    if p.entry_kind == "open":
        return a
    first = np.flatnonzero(fo < p.entry_m)
    if not len(first):
        return -1
    o = data.open[a]
    if p.entry_kind == "conf":
        k = a + int(first[-1])
        return k if d * (data.close[k] - o) > 0 else -1
    if p.entry_kind == "brk":
        hi = data.high[a:a + int(first[-1]) + 1].max()
        lo = data.low[a:a + int(first[-1]) + 1].min()
        c = data.close[a:b + 1]
        ok = (fo >= p.entry_m) & (fo + data.tf_minutes <= p.brk_window) & ((c > hi) if d > 0 else (c < lo))
        j = np.flatnonzero(ok)
        return a + int(j[0]) if len(j) else -1
    raise ValueError(f"Unknown entry {p.entry_kind!r}")


def target_price(p: GFParams, d: int, o: float, gap: float) -> float:
    return o + d * p.fill_f * gap if math.isfinite(p.fill_f) else math.nan


def stop_price(data: GFData, p: GFParams, d: int, t: int, k: int, base: float, atr: float) -> float:
    """k: the decision bar (day-session position)."""
    if p.stop_kind == "ext":
        a = int(data.day_start_idx[t])
        ext = data.low[a:k + 1].min() if d > 0 else data.high[a:k + 1].max()
        return ext - d * (p.stop_f * atr + p.tick)
    if p.stop_kind == "atr":
        return base - d * p.stop_f * atr
    if p.stop_kind == "gap":        # v2: one gap-width (x stop_f) beyond the session open
        o = float(data.s_open[t])
        gap = abs(o - float(setups(data, p)["anchor"][t]))
        return o - d * p.stop_f * gap
    raise ValueError(f"Unknown stop {p.stop_kind!r}")


# ------------------------------------------------------------------------------------------------
# simulation
# ------------------------------------------------------------------------------------------------

def _first(mask: np.ndarray) -> int:
    i = int(np.argmax(mask)) if len(mask) else 0
    return i if len(mask) and mask[i] else -1


def time_exit_bar(data: GFData, p: GFParams, e: int) -> int:
    """All-hours index of the first day-session bar of e's session at or after the time exit (-1: none)."""
    if p.exit_min is None:
        return -1
    L = int(data.sess_last_ah[e])
    fo = data.from_open[e:L + 1]
    j = _first(fo >= p.exit_min)
    return e + j if j >= 0 else -1


def exit_plan(data: GFData, p: GFParams, d: int, e: int, stop: float, target: float) -> tuple[int, str, float]:
    """(exit bar, reason, raw exit price before slippage) of a position filled at all-hours bar e's open."""
    A = data.A
    L = int(data.sess_last_ah[e])
    T = time_exit_bar(data, p, e)
    end = T - 1 if T >= 0 else L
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
    if T >= 0:
        return T, TIME_EXIT, A.o[T]
    return L, (FORCED if L == A.n - 1 else EOD_EXIT), A.c[L]


def exit_plan_v2(data: GFData, p: GFParams, d: int, e: int, stop0: float, target: float, act: float,
                 trail: float, base: float) -> tuple[int, str, float, int, float]:
    """v2 trade management. Returns (exit bar, reason, raw exit price, partial bar or -1, raw partial price).
    The stop starts at stop0; after the bar whose favourable side trades 1 tick through `act` (bar j1), from bar
    j1 + 1 it is the entry price (p50 / be50) or trails `trail` behind the best price of the bars since the fill
    before the current one (trail; never looser than stop0). p50 sells half the contracts at `act` on bar j1 (a
    resting limit, the better of the bar's open and the level) unless that bar stops out first. Stops beat targets
    and the partial on a shared bar; the time exit is at its bar's open."""
    A = data.A
    L = int(data.sess_last_ah[e])
    T = time_exit_bar(data, p, e)
    end = T - 1 if T >= 0 else L
    hi, lo, op = A.h[e:end + 1], A.l[e:end + 1], A.o[e:end + 1]
    tk = p.tick
    n = len(hi)
    j1 = -1
    if p.plan in ("p50", "be50", "trail"):
        j1 = _first(hi >= act + tk) if d > 0 else _first(lo <= act - tk)
    S = np.full(n, stop0)
    if 0 <= j1 < n - 1:
        if p.plan in ("p50", "be50"):
            S[j1 + 1:] = max(stop0, base) if d > 0 else min(stop0, base)
        elif p.plan == "trail":
            if d > 0:
                best = np.maximum.accumulate(hi)[:-1]              # best high of bars 0..j-1, for j = 1..n-1
                S[j1 + 1:] = np.maximum(stop0, best[j1:] - trail)
            else:
                best = np.minimum.accumulate(lo)[:-1]
                S[j1 + 1:] = np.minimum(stop0, best[j1:] + trail)
    js = _first(lo <= S) if d > 0 else _first(hi >= S)
    jt = -1
    if math.isfinite(target):
        jt = _first(hi >= target + tk) if d > 0 else _first(lo <= target - tk)
    jp, praw = -1, math.nan
    if p.plan == "p50" and j1 >= 0 and (js < 0 or j1 < js):
        jp = e + j1
        praw = max(op[j1], act) if d > 0 else min(op[j1], act)
    if js >= 0 and (jt < 0 or js <= jt):
        s_ = e + js
        return s_, STOP_EXIT, (min(A.o[s_], S[js]) if d > 0 else max(A.o[s_], S[js])), jp, praw
    if jt >= 0:
        s_ = e + jt
        return s_, TARGET_EXIT, (max(A.o[s_], target) if d > 0 else min(A.o[s_], target)), jp, praw
    if T >= 0:
        return T, TIME_EXIT, A.o[T], jp, praw
    return L, (FORCED if L == A.n - 1 else EOD_EXIT), A.c[L], jp, praw


def simulate_gf(
    data: GFData,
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
        gap, atr = float(st["gap"][t]), float(st["atr"][t])
        k = decision(data, p, t, d)
        if k < 0:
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
        if p.exit_min is not None and data.from_open[e] >= p.exit_min:
            continue
        o = float(data.s_open[t])
        base = A.o[e]
        if p.is_v2:
            anc = float(st["anchor"][t])
            if p.plan in ANCHOR_PLANS:
                if not d * (anc - base) > 0:             # plans aimed at the anchor need the gap still open
                    continue
                rr = abs(anc - base)
            else:                                        # none / trail: every session; trail measured in gaps
                rr = gap
            target = base + d * p.fill_f * rr if math.isfinite(p.fill_f) else math.nan
            act = base + d * p.act_f * rr
        else:
            target = target_price(p, d, o, gap)
            if math.isfinite(target) and not d * (target - base) > 0:
                continue
        stop = stop_price(data, p, d, t, k, base, atr)
        if not (math.isfinite(stop) and d * (base - stop) > 0):
            continue
        fill_px = costs.fill(base, "buy" if d > 0 else "sell")
        qty = costs.size(equity, fill_px, fill_px - A.price_adj[e])
        if qty <= 0:
            continue
        com = costs.commission(qty)
        jp, pq, ppx = -1, 0.0, math.nan
        if p.is_v2:
            x, why, raw, jp, praw = exit_plan_v2(data, p, d, e, stop, target, act, p.trail_atr * atr, base)
            exit_px = costs.fill(raw, "sell" if d > 0 else "buy", stop=why == STOP_EXIT)
            if jp >= 0:
                mult = costs.multiplier
                pq = math.floor(qty / mult / 2) * mult              # half the whole contracts (none if only 1)
                if pq > 0:
                    ppx = costs.fill(praw, "sell" if d > 0 else "buy")
                else:
                    jp = -1
            realized = d * (exit_px - fill_px) * (qty - pq) - 2 * com
            if pq > 0:
                realized += d * (ppx - fill_px) * pq
                exit_px = (ppx * pq + exit_px * (qty - pq)) / qty   # blended exit price of the two legs
        else:
            x, why, raw = exit_plan(data, p, d, e, stop, target)
            exit_px = costs.fill(raw, "sell" if d > 0 else "buy", stop=why == STOP_EXIT)
            realized = d * (exit_px - fill_px) * qty - 2 * com
        rows.append((k_ah, int(data.pos_of[e]), int(data.pos_of[x]), qty, fill_px, exit_px, com, realized,
                     why == FORCED, why, stop, base, d, p.setup, e, x, target, t, jp, pq, ppx))
        equity += realized
        if why == FORCED:
            break
    cols = list(zip(*rows)) if rows else [()] * 21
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
    sim.part_ah, sim.part_qty, sim.part_px = i64(cols[18]), f_(cols[19]), f_(cols[20])   # v2 partial leg (-1: none)
    return sim


def with_values(p: GFParams, **kw) -> GFParams:
    return replace(p, **kw)
