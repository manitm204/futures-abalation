"""Stage 1 -- backtest integrity checks for the value-area ("80% rule") backtester.

Two layers, as for the other families:
  * `check_sim_integrity` runs on EVERY config's simulation. The trades are re-derived by an independent
    bar-by-bar reference loop (`reference_trades`): per session it re-reads the open against the previous
    session's levels, re-checks the open location / prior close filters and the roll skip from the raw bars,
    walks the session's 1-minute bars one at a time to find the first accepting bracket, then manages the
    position bar by bar (pending exit at the open -> stop -> target -> session close -> invalidation decision),
    written separately from the simulator's per-session slicing and vectorised exit scans, and compared trade
    by trade. On top: every entry follows a bracket-close bar whose close is inside the value area after an
    open outside it, inside the window, filled at the next open; stops / targets sit where the rules put them;
    stop exits touched the stop (and nothing before did), target exits traded through the target, invalidation
    exits follow a 30-minute bracket close outside the value area, session exits are the session's last close;
    nothing is held overnight, no overlap, no leverage, only the final trade may be forced.
    The profiles and value areas themselves are checked against literal loops by tests/unit/test_value_area.py.
  * `truncation_invariance`: re-run on data cut at several points; every trade completed before the cut must
    match the full-data run (empirical look-ahead test, which also covers the profiles and the width calibration).
"""

from __future__ import annotations

import math

import numpy as np
import polars as pl

from src.strategies.value_area.backtest import (
    EOD_EXIT,
    FORCED,
    SIGNAL_EXIT,
    STOP_EXIT,
    TARGET_EXIT,
    CostModel,
    SimResult,
    VAData,
    as_params,
    levels,
    simulate_va,
)
from src.strategies.value_area.config import SKIP_ROLL
from src.utils.config_models import ExecutionConfig

_EPS = 1e-9

CHECKS = ["trades_differ_from_reference", "entry_without_setup", "entry_without_acceptance", "entry_outside_window",
          "entry_fill_not_next_open", "stop_not_per_rule", "target_not_per_rule", "stop_exit_without_touch",
          "stop_fill_better_than_rule", "target_exit_without_trade_through", "target_fill_better_than_rule",
          "signal_exit_without_signal", "signal_exit_not_next_open", "eod_exit_not_at_session_close",
          "exit_before_entry", "position_held_overnight", "two_trades_in_one_session", "overlapping_positions",
          "position_exceeds_equity", "forced_close_not_final_trade", "commission_below_minimum"]


def _session_bounds(data: VAData, t: int) -> tuple[int, int]:
    return int(data.day_start_idx[t]), int(data.day_end_idx[t])


def _setup_side(data: VAData, p, t: int, lv: dict) -> tuple[int, float, float, float]:
    """(side, vah, val, poc) of session t from the previous session's levels, re-derived from raw bars."""
    if t < 1 or not lv["ok"][t - 1]:
        return 0, math.nan, math.nan, math.nan
    a, _ = _session_bounds(data, t)
    pa, pb = _session_bounds(data, t - 1)
    if SKIP_ROLL and data.price_adj[a] != data.price_adj[pb]:
        return 0, math.nan, math.nan, math.nan
    vah, val, poc = float(lv["vah"][t - 1]), float(lv["val"][t - 1]), float(lv["poc"][t - 1])
    o = float(data.open[a])
    ph = max(data.high[i] for i in range(pa, pb + 1))
    pl_ = min(data.low[i] for i in range(pa, pb + 1))
    pc = float(data.close[pb])
    d = 1 if o < val else (-1 if o > vah else 0)
    if d == 0:
        return 0, vah, val, poc
    if p.open_loc == "in_range" and not ((o >= pl_) if d > 0 else (o <= ph)):
        d = 0
    if p.open_loc == "gap" and not ((o < pl_) if d > 0 else (o > ph)):
        d = 0
    if p.prior_close == "inside" and not (val <= pc <= vah):
        d = 0
    if d != 0 and p.open_dist != "any":
        dist = (val - o) if d > 0 else (o - vah)
        lim = p.open_dist_f * (vah - val)
        if (p.open_dist == "near" and not dist <= lim) or (p.open_dist == "far" and not dist > lim):
            d = 0
    if (p.side_mode == "long" and d < 0) or (p.side_mode == "short" and d > 0):
        d = 0
    return d, vah, val, poc


def _target(p, d: int, vah: float, val: float, poc: float) -> float:
    w = vah - val
    return {"poc": poc, "far": vah if d > 0 else val, "eod": math.nan,
            "beyond": (vah + p.target_f * w) if d > 0 else (val - p.target_f * w)}[p.target]


def _bracket_end(data: VAData, i: int, b: int, m: int) -> bool:
    return i == b or data.fo[i + 1] // m != data.fo[i] // m


def reference_trades(data: VAData, p, exec_config: ExecutionConfig, starting_equity: float) -> list[tuple]:
    """Bar-by-bar reference: [(decision bar, entry bar, exit bar, side, reason, qty)] (all-hours indices)."""
    A = data.A
    N = A.n
    lv = levels(data, p)
    costs = CostModel.for_symbol(exec_config, p.symbol)
    tick = p.tick
    out: list[tuple] = []
    equity = starting_equity
    for t in range(data.n_sess):
        d, vah, val, poc = _setup_side(data, p, t, lv)
        if d == 0:
            continue
        a, b = _session_bounds(data, t)
        # -- first accepting bracket, one bar at a time --
        k, run = -1, 0
        for i in range(a, b + 1):
            if not _bracket_end(data, i, b, p.accept_m):
                continue
            c = data.close[i]
            run = run + 1 if (val <= c <= vah) else 0
            if run >= p.accept_n:
                k = i
                break
        if k < 0 or data.fo[k] + 1 > p.window:
            continue
        k_ah = int(data.rth_ah[k])
        e = k_ah + 1
        if not (e < N and A.is_rth[e] and A.session[e] == A.session[k_ah]):
            continue
        base = A.o[e]
        w = vah - val
        target = _target(p, d, vah, val, poc)
        if math.isfinite(target) and not d * (target - base) > 0:
            continue
        if p.stop_kind == "ext":
            seg = range(a, k + 1)
            ext = min(data.low[i] for i in seg) if d > 0 else max(data.high[i] for i in seg)
            stop = ext - d * (p.stop_f * w + tick)
        else:
            stop = base - d * p.stop_f * w
        if not (math.isfinite(stop) and d * (base - stop) > 0):
            continue
        fill_px = costs.fill(base, "buy" if d > 0 else "sell")
        qty = costs.size(equity, fill_px, fill_px - A.price_adj[e])
        if qty <= 0:
            continue
        # -- manage the position bar by bar --
        pending_exit, x, why, raw = False, None, None, None
        j = e
        while True:
            if pending_exit:
                x, why, raw = j, SIGNAL_EXIT, A.o[j]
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
            if p.invalidate:
                i = int(data.pos_of[j])
                if _bracket_end(data, i, b, p.inval_m) and ((A.c[j] < val) if d > 0 else (A.c[j] > vah)):
                    pending_exit = True
            j += 1
        px = costs.fill(raw, "sell" if d > 0 else "buy", stop=why == STOP_EXIT)
        equity += d * (px - fill_px) * qty - 2 * costs.commission(qty)
        out.append((k_ah, e, x, d, why, qty))
        if why == FORCED:
            break
    return out


def check_sim_integrity(sim: SimResult, data: VAData, exec_config: ExecutionConfig, cfg) -> list[str]:
    issues: set[str] = set()
    p = as_params(cfg)
    A = data.A
    lv = levels(data, p)
    tick = p.tick
    if not sim.stressed:
        ref = reference_trades(data, p, exec_config, exec_config.starting_equity)
        got = list(zip(sim.signal_idx.tolist(), sim.entry_ah.tolist(), sim.exit_ah.tolist(), sim.side.tolist(),
                       sim.exit_reason.tolist(), sim.quantity.tolist()))
        if len(ref) != len(got) or any(a[:5] != b[:5] or abs(a[5] - b[5]) > 1e-6 for a, b in zip(ref, got)):
            issues.add("trades_differ_from_reference")
    sessions = []
    for n in range(len(sim.entry_idx)):
        k_ah, e, x, d, why = int(sim.signal_idx[n]), int(sim.entry_ah[n]), int(sim.exit_ah[n]), int(sim.side[n]), \
            sim.exit_reason[n]
        k = int(data.pos_of[k_ah])
        t = int(data.sess[k]) if k >= 0 else -1
        sessions.append(t)
        side, vah, val, poc = _setup_side(data, p, t, lv) if t >= 0 else (0, math.nan, math.nan, math.nan)
        if side != d:
            issues.add("entry_without_setup")
            continue
        a, b = _session_bounds(data, t)
        if not (_bracket_end(data, k, b, p.accept_m) and val <= data.close[k] <= vah):
            issues.add("entry_without_acceptance")
        if p.accept_n > 1:   # the brackets before must close inside too
            prev = [i for i in range(a, k) if _bracket_end(data, i, b, p.accept_m)][-(p.accept_n - 1):]
            if len(prev) < p.accept_n - 1 or not all(val <= data.close[i] <= vah for i in prev):
                issues.add("entry_without_acceptance")
        if data.fo[k] + 1 > p.window:
            issues.add("entry_outside_window")
        if not sim.stressed and e != k_ah + 1:
            issues.add("entry_fill_not_next_open")
        if abs(sim.entry_base[n] - A.o[e]) > _EPS or d * (sim.entry_px[n] - sim.entry_base[n]) < -_EPS:
            issues.add("entry_fill_not_next_open")
        base, w = sim.entry_base[n], vah - val
        if p.stop_kind == "ext":
            ext = data.low[a:k + 1].min() if d > 0 else data.high[a:k + 1].max()
            stop = ext - d * (p.stop_f * w + tick)
        else:
            stop = base - d * p.stop_f * w
        if abs(sim.stop_level[n] - stop) > 1e-9 * max(1.0, abs(stop)):
            issues.add("stop_not_per_rule")
        target = _target(p, d, vah, val, poc)
        tl = sim.target_level[n]
        if not ((math.isnan(target) and math.isnan(tl)) or abs(tl - target) <= 1e-9 * max(1.0, abs(target))):
            issues.add("target_not_per_rule")
        if x < e:
            issues.add("exit_before_entry")
        if A.session[x] != A.session[e] or not A.is_rth[x]:
            issues.add("position_held_overnight")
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
        elif why == SIGNAL_EXIT:
            j = x - 1
            if (not p.invalidate or j < e or not _bracket_end(data, int(data.pos_of[j]), b, p.inval_m)
                    or not ((A.c[j] < val) if d > 0 else (A.c[j] > vah))):
                issues.add("signal_exit_without_signal")
            if any(hit(i) for i in range(e, x)):
                issues.add("stop_exit_without_touch")
            if d * (A.o[x] - sim.exit_px[n]) < -_EPS:
                issues.add("signal_exit_not_next_open")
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


def _cut_data(bars: pl.DataFrame, frac: float | None) -> VAData:
    key = (id(bars), bars.height, frac)
    if key not in _CUTS:
        b = bars.sort("bar_open_ts")
        _CUTS[key] = VAData(b if frac is None else b.head(int(b.height * frac)))
    return _CUTS[key]


def truncation_invariance(
    bars: pl.DataFrame, cfg, *, exec_config: ExecutionConfig,
    cut_fracs: tuple[float, ...] = (0.35, 0.6, 0.85),
) -> list[str]:
    """Return a list of mismatch descriptions (empty = no look-ahead detected)."""
    eq0 = exec_config.starting_equity
    full = simulate_va(_cut_data(bars, None), cfg, exec_config=exec_config, starting_equity=eq0)
    problems: list[str] = []
    for frac in cut_fracs:
        part = simulate_va(_cut_data(bars, frac), cfg, exec_config=exec_config, starting_equity=eq0)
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
