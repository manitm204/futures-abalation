"""Stage 1 -- backtest integrity checks for the gap-fade backtester.

Two layers, as for the other families:
  * `check_sim_integrity` runs on EVERY config's simulation. The trades are re-derived by an independent
    bar-by-bar reference loop (`reference_trades`): per session it re-computes the prior session's close / high /
    low and the 14-session ATR from the raw 1-minute bars with plain loops, re-checks the gap size, location,
    side and roll filters, walks the session's bars one at a time to find the entry decision, then manages the
    position bar by bar (time exit at the open -> stop -> target -> session close), written separately from the
    simulator's vectorised scans, and compared trade by trade. On top: every entry follows a qualifying gap and
    a valid decision bar, filled at the next open before the time exit; stops / targets sit where the rules put
    them; stop exits touched the stop (and nothing before did), target exits traded through the target, time
    exits are the first bar at / after the exit time, session exits are the session's last close; nothing is
    held overnight, no overlap, no leverage, only the final trade may be forced.
  * `truncation_invariance`: re-run on data cut at several points; every trade completed before the cut must
    match the full-data run (empirical look-ahead test, which also covers the ATR and the prior-session levels).
"""

from __future__ import annotations

import math

import numpy as np
import polars as pl

from src.strategies.gap_fade.backtest import (
    EOD_EXIT,
    FORCED,
    STOP_EXIT,
    TARGET_EXIT,
    TIME_EXIT,
    CostModel,
    GFData,
    SimResult,
    as_params,
    simulate_gf,
)
from src.strategies.gap_fade.config import SKIP_ROLL
from src.utils.config_models import ExecutionConfig

_EPS = 1e-9

CHECKS = ["trades_differ_from_reference", "entry_without_setup", "entry_without_decision",
          "entry_fill_not_next_open", "entry_after_time_exit", "stop_not_per_rule", "target_not_per_rule",
          "stop_exit_without_touch", "stop_fill_better_than_rule", "target_exit_without_trade_through",
          "target_fill_better_than_rule", "time_exit_not_at_exit_time", "eod_exit_not_at_session_close",
          "exit_before_entry", "position_held_overnight", "two_trades_in_one_session", "overlapping_positions",
          "position_exceeds_equity", "forced_close_not_final_trade", "commission_below_minimum"]


def _session_bounds(data: GFData, t: int) -> tuple[int, int]:
    return int(data.day_start_idx[t]), int(data.day_end_idx[t])


_HLC: dict = {}


def _session_hlc(data: GFData, t: int) -> tuple[float, float, float]:
    """Session t's day-session high / low / last close by a plain loop over its bars (cached per data object;
    independent of the simulator's vectorised session summaries)."""
    key = id(data)
    if key not in _HLC or _HLC[key][0] is not data:
        hlc = []
        for u in range(data.n_sess):
            a, b = _session_bounds(data, u)
            h, lo = -math.inf, math.inf
            for i in range(a, b + 1):
                h, lo = max(h, float(data.high[i])), min(lo, float(data.low[i]))
            hlc.append((h, lo, float(data.close[b])))
        _HLC[key] = (data, hlc)
    return _HLC[key][1][t]


def _ref_atr(data: GFData, t: int, n: int) -> float:
    """Mean true range of sessions t - n .. t - 1, from raw bars."""
    if t < n + 1:
        return math.nan
    trs = []
    for s in range(t - n, t):
        h, lo, _ = _session_hlc(data, s)
        pc = _session_hlc(data, s - 1)[2]
        trs.append(max(h, pc) - min(lo, pc))
    return sum(trs) / n


_ON: dict = {}


def _overnight(data: GFData, t: int) -> tuple[float, float]:
    """Session t's overnight high / low: its all-hours bars before the first day-session bar, by a plain backward
    walk (cached per data object)."""
    key = id(data)
    if key not in _ON or _ON[key][0] is not data:
        A = data.A
        out = []
        for u in range(data.n_sess):
            f = int(data.rth_ah[data.day_start_idx[u]])
            h, lo = -math.inf, math.inf
            i = f - 1
            while i >= 0 and A.session[i] == A.session[f]:
                if not A.is_rth[i]:
                    h, lo = max(h, float(A.h[i])), min(lo, float(A.l[i]))
                i -= 1
            out.append((h, lo) if h > -math.inf else (math.nan, math.nan))
        _ON[key] = (data, out)
    return _ON[key][1][t]


def _v2_filter_ok(data: GFData, p, t: int, g: float, atr: float, slow: float) -> bool:
    f = p.filter_kind
    if f == "none":
        return True
    if f == "no_mon":
        return int(data.days[t].astype("datetime64[D]").astype(object).weekday()) != 0
    if f in ("with", "against"):
        a, b = _session_bounds(data, t - 1)
        mv = float(data.close[b]) - float(data.open[a])
        if mv == 0:
            return False
        same = (mv > 0) == (g > 0)
        return same if f == "with" else not same
    if f in ("on_ext", "on_in"):
        h, lo = _overnight(data, t)
        if not (math.isfinite(h) and h - lo > 0):
            return False
        o = float(data.open[_session_bounds(data, t)[0]])
        ext = (o >= h - p.on_f * (h - lo)) if g > 0 else (o <= lo + p.on_f * (h - lo))
        return ext if f == "on_ext" else not ext
    if f in ("vol_hi", "vol_lo"):
        hiv = atr > p.vol_ratio * slow
        return hiv if f == "vol_hi" else not hiv
    raise ValueError(f)


def _setup(data: GFData, p, t: int) -> tuple[int, float, float, float]:
    """(side, anchor, |gap|, ATR) of session t, re-derived from raw bars."""
    if t < 1:
        return 0, math.nan, math.nan, math.nan
    a, _ = _session_bounds(data, t)
    _, pb = _session_bounds(data, t - 1)
    if SKIP_ROLL and data.price_adj[a] != data.price_adj[pb]:
        return 0, math.nan, math.nan, math.nan
    atr = _ref_atr(data, t, p.atr_len)
    if not (math.isfinite(atr) and atr > 0):
        return 0, math.nan, math.nan, math.nan
    ph, pl_, pc = _session_hlc(data, t - 1)
    anchor = pc if p.anchor == "pc" else (ph + pl_) / 2.0
    o = float(data.open[a])
    g = o - anchor
    if g == 0:
        return 0, anchor, 0.0, atr
    size = abs(g) / atr
    if size < p.gap_min - 1e-12 or size > p.gap_max + 1e-12:
        return 0, anchor, abs(g), atr
    if p.gap_loc == "inside" and not (pl_ <= o <= ph):
        return 0, anchor, abs(g), atr
    if p.gap_loc == "outside" and not (o > ph or o < pl_):
        return 0, anchor, abs(g), atr
    d = 1 if g < 0 else -1
    if (p.side_mode == "long" and d < 0) or (p.side_mode == "short" and d > 0):
        d = 0
    if d != 0 and getattr(p, "warmup", 0):
        slow = _ref_atr(data, t, p.vol_len)
        if t < p.warmup or not math.isfinite(slow) or not _v2_filter_ok(data, p, t, g, atr, slow):
            d = 0
    return d, anchor, abs(g), atr


def _decision(data: GFData, p, t: int, d: int) -> int:
    """Bar-by-bar: the entry decision bar (day-session position) or -1."""
    a, b = _session_bounds(data, t)
    if p.entry_kind == "open":
        return a
    o = data.open[a]
    last_in = -1
    hi, lo = -math.inf, math.inf
    for i in range(a, b + 1):
        if data.fo[i] < p.entry_m:
            last_in = i
            hi, lo = max(hi, data.high[i]), min(lo, data.low[i])
            continue
        if p.entry_kind == "conf":
            break
        if data.fo[i] + 1 > p.brk_window:
            break
        if (data.close[i] > hi) if d > 0 else (data.close[i] < lo):
            return i if last_in >= 0 else -1
    if p.entry_kind == "conf" and last_in >= 0 and d * (data.close[last_in] - o) > 0:
        return last_in
    return -1


def reference_trades(data: GFData, p, exec_config: ExecutionConfig, starting_equity: float) -> list[tuple]:
    """Bar-by-bar reference: [(decision bar, entry bar, exit bar, side, reason, qty)] (all-hours indices)."""
    A = data.A
    N = A.n
    costs = CostModel.for_symbol(exec_config, p.symbol)
    tick = p.tick
    out: list[tuple] = []
    equity = starting_equity
    for t in range(data.n_sess):
        d, anchor, gap, atr = _setup(data, p, t)
        if d == 0:
            continue
        a, b = _session_bounds(data, t)
        k = _decision(data, p, t, d)
        if k < 0:
            continue
        k_ah = int(data.rth_ah[k])
        e = k_ah + 1
        if not (e < N and A.is_rth[e] and A.session[e] == A.session[k_ah]):
            continue
        if p.exit_min is not None and data.from_open[e] >= p.exit_min:
            continue
        base = A.o[e]
        o = float(data.open[a])
        if p.is_v2:
            if p.plan in ("full", "half", "p50", "be50"):
                if not d * (anchor - base) > 0:
                    continue
                rr = abs(anchor - base)
            else:
                rr = gap
            target = base + d * p.fill_f * rr if math.isfinite(p.fill_f) else math.nan
            act = base + d * p.act_f * rr
        else:
            target = o + d * p.fill_f * gap if math.isfinite(p.fill_f) else math.nan
            if math.isfinite(target) and not d * (target - base) > 0:
                continue
        if p.stop_kind == "ext":
            seg = range(a, k + 1)
            ext = min(data.low[i] for i in seg) if d > 0 else max(data.high[i] for i in seg)
            stop = ext - d * (p.stop_f * atr + tick)
        elif p.stop_kind == "gap":
            stop = o - d * p.stop_f * gap
        else:
            stop = base - d * p.stop_f * atr
        if not (math.isfinite(stop) and d * (base - stop) > 0):
            continue
        fill_px = costs.fill(base, "buy" if d > 0 else "sell")
        qty = costs.size(equity, fill_px, fill_px - A.price_adj[e])
        if qty <= 0:
            continue
        if p.is_v2:
            out.append(_ref_v2_trade(data, p, costs, k_ah, e, d, base, stop, target, act, p.trail_atr * atr,
                                     fill_px, qty))
            equity += out[-1][-1]
            if out[-1][4] == FORCED:
                break
            continue
        x, why, raw = None, None, None
        j = e
        while True:
            if j > e and p.exit_min is not None and data.from_open[j] >= p.exit_min:
                x, why, raw = j, TIME_EXIT, A.o[j]
                break
            if (A.l[j] <= stop) if d > 0 else (A.h[j] >= stop):
                x, why, raw = j, STOP_EXIT, (min(A.o[j], stop) if d > 0 else max(A.o[j], stop))
                break
            if math.isfinite(target) and ((A.h[j] >= target + tick) if d > 0 else (A.l[j] <= target - tick)):
                x, why, raw = j, TARGET_EXIT, (max(A.o[j], target) if d > 0 else min(A.o[j], target))
                break
            if data.last_rth[j]:
                x, why, raw = j, (FORCED if j == N - 1 else EOD_EXIT), A.c[j]
                break
            j += 1
        px = costs.fill(raw, "sell" if d > 0 else "buy", stop=why == STOP_EXIT)
        equity += d * (px - fill_px) * qty - 2 * costs.commission(qty)
        out.append((k_ah, e, x, d, why, qty))
        if why == FORCED:
            break
    return out


def _ref_v2_trade(data: GFData, p, costs, k_ah: int, e: int, d: int, base: float, stop0: float, target: float,
                  act: float, trail: float, fill_px: float, qty: float) -> tuple:
    """One v2 position managed bar by bar: (decision, entry, exit, side, reason, qty, partial bar, partial qty,
    blended exit price, realized)."""
    A = data.A
    N = A.n
    tick = p.tick
    stop = stop0
    active = False
    best = -math.inf if d > 0 else math.inf
    jp, pq, ppx = -1, 0.0, math.nan
    j = e
    while True:
        if j > e and p.exit_min is not None and data.from_open[j] >= p.exit_min:
            x, why, raw = j, TIME_EXIT, A.o[j]
            break
        if (A.l[j] <= stop) if d > 0 else (A.h[j] >= stop):
            x, why, raw = j, STOP_EXIT, (min(A.o[j], stop) if d > 0 else max(A.o[j], stop))
            break
        through = (A.h[j] >= act + tick) if d > 0 else (A.l[j] <= act - tick)
        if p.plan == "p50" and jp < 0 and through:
            n_half = math.floor(qty / costs.multiplier / 2) * costs.multiplier
            if n_half > 0:
                jp, pq = j, n_half
                ppx = costs.fill(max(A.o[j], act) if d > 0 else min(A.o[j], act), "sell" if d > 0 else "buy")
        if math.isfinite(target) and ((A.h[j] >= target + tick) if d > 0 else (A.l[j] <= target - tick)):
            x, why, raw = j, TARGET_EXIT, (max(A.o[j], target) if d > 0 else min(A.o[j], target))
            break
        if data.last_rth[j]:
            x, why, raw = j, (FORCED if j == N - 1 else EOD_EXIT), A.c[j]
            break
        # after the bar: activation, then the next bar's stop
        best = max(best, A.h[j]) if d > 0 else min(best, A.l[j])
        if through:
            active = True
        if active and p.plan in ("p50", "be50"):
            stop = max(stop0, base) if d > 0 else min(stop0, base)
        elif active and p.plan == "trail":
            stop = max(stop0, best - trail) if d > 0 else min(stop0, best + trail)
        j += 1
    px = costs.fill(raw, "sell" if d > 0 else "buy", stop=why == STOP_EXIT)
    realized = d * (px - fill_px) * (qty - pq) - 2 * costs.commission(qty)
    blended = px
    if pq > 0:
        realized += d * (ppx - fill_px) * pq
        blended = (ppx * pq + px * (qty - pq)) / qty
    return (k_ah, e, x, d, why, qty, jp, pq, blended, realized)


def check_sim_integrity(sim: SimResult, data: GFData, exec_config: ExecutionConfig, cfg) -> list[str]:
    issues: set[str] = set()
    p = as_params(cfg)
    A = data.A
    tick = p.tick
    if not sim.stressed:
        ref = reference_trades(data, p, exec_config, exec_config.starting_equity)
        got = list(zip(sim.signal_idx.tolist(), sim.entry_ah.tolist(), sim.exit_ah.tolist(), sim.side.tolist(),
                       sim.exit_reason.tolist(), sim.quantity.tolist()))
        if len(ref) != len(got) or any(a[:5] != b[:5] or abs(a[5] - b[5]) > 1e-6 for a, b in zip(ref, got)):
            issues.add("trades_differ_from_reference")
        elif p.is_v2:   # v2: the partial leg and the blended exit price must match too
            for a, n_ in zip(ref, range(len(got))):
                if (a[6] != int(sim.part_ah[n_]) or abs(a[7] - float(sim.part_qty[n_])) > 1e-6
                        or abs(a[8] - float(sim.exit_px[n_])) > 1e-6 or abs(a[9] - float(sim.realized_pnl[n_])) > 1e-4):
                    issues.add("trades_differ_from_reference")
                    break
    sessions = []
    for n in range(len(sim.entry_idx)):
        k_ah, e, x, d, why = int(sim.signal_idx[n]), int(sim.entry_ah[n]), int(sim.exit_ah[n]), int(sim.side[n]), \
            sim.exit_reason[n]
        k = int(data.pos_of[k_ah])
        t = int(data.sess[k]) if k >= 0 else -1
        sessions.append(t)
        side, anchor, gap, atr = _setup(data, p, t) if t >= 0 else (0, math.nan, math.nan, math.nan)
        if side != d:
            issues.add("entry_without_setup")
            continue
        a, b = _session_bounds(data, t)
        if _decision(data, p, t, d) != k:
            issues.add("entry_without_decision")
        if not sim.stressed and e != k_ah + 1:
            issues.add("entry_fill_not_next_open")
        if abs(sim.entry_base[n] - A.o[e]) > _EPS or d * (sim.entry_px[n] - sim.entry_base[n]) < -_EPS:
            issues.add("entry_fill_not_next_open")
        if p.exit_min is not None and data.from_open[e] >= p.exit_min:
            issues.add("entry_after_time_exit")
        base = sim.entry_base[n]
        o = float(data.open[a])
        if p.stop_kind == "ext":
            ext = data.low[a:k + 1].min() if d > 0 else data.high[a:k + 1].max()
            stop = ext - d * (p.stop_f * atr + tick)
        elif p.stop_kind == "gap":
            stop = o - d * p.stop_f * gap
        else:
            stop = base - d * p.stop_f * atr
        if abs(sim.stop_level[n] - stop) > 1e-9 * max(1.0, abs(stop)):
            issues.add("stop_not_per_rule")
        if p.is_v2:
            rr = abs(anchor - base) if p.plan in ("full", "half", "p50", "be50") else gap
            target = base + d * p.fill_f * rr if math.isfinite(p.fill_f) else math.nan
        else:
            target = o + d * p.fill_f * gap if math.isfinite(p.fill_f) else math.nan
        tl = sim.target_level[n]
        if not ((math.isnan(target) and math.isnan(tl)) or abs(tl - target) <= 1e-9 * max(1.0, abs(target))):
            issues.add("target_not_per_rule")
        if x < e:
            issues.add("exit_before_entry")
        if A.session[x] != A.session[e] or not A.is_rth[x]:
            issues.add("position_held_overnight")
        if p.is_v2:   # moving stops and partials: the bar-by-bar reference comparison above checks the exits
            if why == TIME_EXIT and (data.from_open[x] < p.exit_min
                                     or any(data.from_open[j] >= p.exit_min for j in range(e + 1, x))):
                issues.add("time_exit_not_at_exit_time")
            if why == EOD_EXIT and not data.last_rth[x]:
                issues.add("eod_exit_not_at_session_close")
            continue
        hit = (lambda j: A.l[j] <= stop) if d > 0 else (lambda j: A.h[j] >= stop)
        thr = (lambda j: A.h[j] >= target + tick) if d > 0 else (lambda j: A.l[j] <= target - tick)
        if why == STOP_EXIT:
            if not hit(x) or any(hit(j) for j in range(e, x)):
                issues.add("stop_exit_without_touch")
            rule = min(A.o[x], stop) if d > 0 else max(A.o[x], stop)
            if d * (rule - sim.exit_px[n]) < -_EPS:
                issues.add("stop_fill_better_than_rule")
        elif why == TARGET_EXIT:
            if not math.isfinite(target) or not thr(x) or any(thr(j) for j in range(e, x)) or hit(x):
                issues.add("target_exit_without_trade_through")
            rule = max(A.o[x], target) if d > 0 else min(A.o[x], target)
            if d * (rule - sim.exit_px[n]) < -_EPS:
                issues.add("target_fill_better_than_rule")
        elif why == TIME_EXIT:
            if (p.exit_min is None or data.from_open[x] < p.exit_min
                    or any(data.from_open[j] >= p.exit_min for j in range(e + 1, x))):
                issues.add("time_exit_not_at_exit_time")
            if any(hit(j) for j in range(e, x)):
                issues.add("stop_exit_without_touch")
            if d * (A.o[x] - sim.exit_px[n]) < -_EPS:
                issues.add("time_exit_not_at_exit_time")
        else:   # eod_exit / forced_close
            if why == EOD_EXIT and not data.last_rth[x]:
                issues.add("eod_exit_not_at_session_close")
    if len(sessions) != len(set(sessions)):
        issues.add("two_trades_in_one_session")
    e_, x_ = sim.entry_ah, sim.exit_ah
    if len(e_) > 1 and ((sim.signal_idx[1:] < x_[:-1]).any() or (e_[1:] <= x_[:-1]).any()):
        issues.add("overlapping_positions")
    eq_before = exec_config.starting_equity + np.concatenate([[0.0], np.cumsum(sim.realized_pnl)[:-1]])
    raw_entry = sim.entry_px - A.price_adj[e_] if len(e_) else np.array([])
    if len(e_) and (sim.quantity * raw_entry + sim.entry_commission > eq_before + 1e-6).any():
        issues.add("position_exceeds_equity")
    if len(e_) and sim.forced_close[:-1].any():
        issues.add("forced_close_not_final_trade")
    if len(e_) and (sim.entry_commission < exec_config.commission_minimum - _EPS).any():
        issues.add("commission_below_minimum")
    return [c for c in CHECKS if c in issues]


_CUTS: dict = {}


def _cut_data(bars: pl.DataFrame, frac: float | None) -> GFData:
    key = (id(bars), bars.height, frac)
    if key not in _CUTS:
        b = bars.sort("bar_open_ts")
        _CUTS[key] = GFData(b if frac is None else b.head(int(b.height * frac)))
    return _CUTS[key]


def truncation_invariance(
    bars: pl.DataFrame, cfg, *, exec_config: ExecutionConfig,
    cut_fracs: tuple[float, ...] = (0.35, 0.6, 0.85),
) -> list[str]:
    """Return a list of mismatch descriptions (empty = no look-ahead detected)."""
    eq0 = exec_config.starting_equity
    full = simulate_gf(_cut_data(bars, None), cfg, exec_config=exec_config, starting_equity=eq0)
    problems: list[str] = []
    for frac in cut_fracs:
        part = simulate_gf(_cut_data(bars, frac), cfg, exec_config=exec_config, starting_equity=eq0)
        done = ~part.forced_close
        k = int(done.sum())
        if k > len(full.entry_idx):
            problems.append(f"cut@{frac}: truncated run has more completed trades")
            continue
        for name in ("signal_idx", "entry_ah", "exit_ah", "quantity", "entry_px", "exit_px", "side", "stop_level",
                     "target_level"):
            a, b = getattr(part, name)[done], getattr(full, name)[:k]
            if not np.allclose(a, b, rtol=0, atol=1e-9, equal_nan=True):
                problems.append(f"cut@{frac}: {name} differs from full-data run")
                break
    return problems
