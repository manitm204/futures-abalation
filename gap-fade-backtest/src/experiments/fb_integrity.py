"""Stage 1 -- backtest integrity checks for the Fibonacci pullback backtester.

Two layers, as for the other families:
  * `check_sim_integrity` runs on EVERY config's simulation. The trades are re-derived by an
    independent bar-by-bar reference loop (`reference_trades`: pending entry -> position exits ->
    the live leg's order / decision -> leg cancellation, one bar at a time, written separately from
    the simulator's per-leg vectorised scans), then compared trade by trade. On top: every entry is at
    the leg's level, inside the entry window, on the leg's side, with the trend filter holding at the
    decision; fills are no better than the rule; the stop and target sit where the rule puts them; stop
    exits touched the stop, target exits traded through the target, session exits are the session's last
    close; nothing is held overnight, no overlap, no leverage, only the final trade may be forced.
    The leg tables (pivot / session legs) are checked against literal loops by tests/unit/test_fibonacci.py.
  * `truncation_invariance`: re-run on data cut at several points; every trade completed before the
    cut must match the full-data run (empirical look-ahead test, which also covers the legs).
"""

from __future__ import annotations

import math

import numpy as np
import polars as pl

from src.strategies.fibonacci.backtest import (
    ATR_PERIOD,
    EOD_EXIT,
    FORCED,
    STOP_EXIT,
    TARGET_EXIT,
    CostModel,
    FBData,
    SimResult,
    as_params,
    leg_level,
    legs_for,
    pine,
    simulate_fb,
    stop_price,
    target_price,
    trend_ok,
)
from src.utils.config_models import ExecutionConfig

_EPS = 1e-9

CHECKS = ["trades_differ_from_reference", "entry_not_at_level", "entry_without_trend", "entry_outside_window",
          "entry_fill_better_than_rule", "stop_not_per_rule", "target_not_per_rule", "stop_exit_without_touch",
          "stop_fill_better_than_rule", "target_exit_without_touch", "target_fill_better_than_rule",
          "eod_exit_not_at_session_close", "exit_before_entry", "position_held_overnight",
          "overlapping_positions", "position_exceeds_equity", "forced_close_not_final_trade",
          "commission_below_minimum"]


def reference_trades(data: FBData, p, exec_config: ExecutionConfig, starting_equity: float) -> list[tuple]:
    """Bar-by-bar reference: [(decision bar, entry bar, exit bar, side, reason, qty)] (all-hours indices)."""
    A = data.A
    N = A.n
    lg = legs_for(data, p)
    okL, okS = trend_ok(data, p)
    win = data.window(p.last_entry)
    atr = pine.atr(A.h, A.l, A.c, ATR_PERIOD)
    costs = CostModel.for_symbol(exec_config, p.symbol)
    tick = costs.tick
    limit = p.trigger == "limit"
    out: list[tuple] = []
    equity = starting_equity
    pos = None              # dict while in a position
    pending = None          # close trigger: (k, leg index) to fill at the next bar's open
    last_exit = -1          # bar of the last exit (decisions allowed from it; limit fills after it)
    li = 0                  # current leg pointer
    used = np.zeros(len(lg.d), bool)
    cancelled = np.zeros(len(lg.d), bool)

    def open_pos(i, k, e, base, limit_fill):
        nonlocal pos
        d, ext, org = int(lg.d[i]), float(lg.ext[i]), float(lg.org[i])
        P = leg_level(d, ext, org, p.level)
        stop = stop_price(p, d, ext, org, P, base, atr[k])
        if not (math.isfinite(stop) and d * (base - stop) > 0):
            return
        target = target_price(p, d, ext, org, base, stop)
        if not (math.isfinite(target) and d * (target - base) > 0):
            return
        fill_px = costs.fill(base, "buy" if d > 0 else "sell")
        qty = costs.size(equity, fill_px, fill_px - A.price_adj[e])
        if qty <= 0:
            return
        pos = {"k": k, "e": e, "d": d, "stop": stop, "target": target, "qty": qty, "fill": fill_px,
               "t_from": e + 1 if limit_fill else e}

    def close(x, why, raw):
        nonlocal pos, equity, last_exit
        d = pos["d"]
        px = costs.fill(raw, "sell" if d > 0 else "buy", stop=why == STOP_EXIT)
        equity += d * (px - pos["fill"]) * pos["qty"] - 2 * costs.commission(pos["qty"])
        out.append((pos["k"], pos["e"], x, d, why, pos["qty"]))
        pos = None
        last_exit = x

    for t in range(N):
        # a) a close-trigger decision made at t-1 fills at this open
        if pending is not None:
            k, i = pending
            pending = None
            open_pos(i, k, t, A.o[t], False)
        # b) position exits at bar t
        if pos is not None and t >= pos["e"]:
            d, stop, tgt = pos["d"], pos["stop"], pos["target"]
            hit_stop = A.l[t] <= stop if d > 0 else A.h[t] >= stop
            hit_tgt = t >= pos["t_from"] and (A.h[t] >= tgt + tick if d > 0 else A.l[t] <= tgt - tick)
            if hit_stop:
                close(t, STOP_EXIT, min(A.o[t], stop) if d > 0 else max(A.o[t], stop))
            elif hit_tgt:
                close(t, TARGET_EXIT, max(A.o[t], tgt) if d > 0 else min(A.o[t], tgt))
            elif data.last_rth[t]:
                close(t, FORCED if t == N - 1 else EOD_EXIT, A.c[t])
                if t == N - 1:
                    break
            if out and out[-1][4] == FORCED:
                break
        # the leg live at bar t (orders live in [conf + 1, end])
        while li < len(lg.d) and lg.end[li] < t:
            li += 1
        if li >= len(lg.d) or not (lg.conf[li] < t <= lg.end[li]):
            continue
        i = li
        d, ext, org, pre = int(lg.d[i]), float(lg.ext[i]), float(lg.org[i]), float(lg.pre[i])
        P = leg_level(d, ext, org, p.level)
        first_touch = pre > P if d > 0 else pre < P
        # c) the order / decision at bar t
        if pos is None and pending is None and not used[i] and not cancelled[i] and first_touch:
            ok = okL if d > 0 else okS
            if limit:
                touch = A.l[t] <= P - tick if d > 0 else A.h[t] >= P + tick
                if t > last_exit and win[t] and ok[t - 1] and touch:
                    used[i] = True
                    base = min(A.o[t], P) if d > 0 else max(A.o[t], P)
                    open_pos(i, t - 1, t, base, True)
                    if pos is not None:              # the fill bar's own stop check
                        stop = pos["stop"]
                        if (A.l[t] <= stop) if d > 0 else (A.h[t] >= stop):
                            close(t, STOP_EXIT, min(A.o[t], stop) if d > 0 else max(A.o[t], stop))
                        elif data.last_rth[t]:
                            close(t, FORCED if t == N - 1 else EOD_EXIT, A.c[t])
                            if t == N - 1:
                                break
            else:
                touch = (A.l[t] <= P and A.c[t] > P) if d > 0 else (A.h[t] >= P and A.c[t] < P)
                if t >= last_exit and touch and ok[t] and data.fill_ok[t] and t + 1 < N and win[t + 1]:
                    used[i] = True
                    pending = (t, i)
        # d) the leg is cancelled for later bars once a bar trades beyond its extreme
        if (A.h[t] > ext) if d > 0 else (A.l[t] < ext):
            cancelled[i] = True
    return out


def check_sim_integrity(sim: SimResult, data: FBData, exec_config: ExecutionConfig, cfg) -> list[str]:
    issues: set[str] = set()
    p = as_params(cfg)
    A = data.A
    costs = CostModel.for_symbol(exec_config, p.symbol)
    tick = costs.tick
    okL, okS = trend_ok(data, p)
    win = data.window(p.last_entry)
    lg = legs_for(data, p)
    if not sim.stressed:
        ref = reference_trades(data, p, exec_config, exec_config.starting_equity)
        got = list(zip(sim.signal_idx.tolist(), sim.entry_ah.tolist(), sim.exit_ah.tolist(), sim.side.tolist(),
                       sim.exit_reason.tolist(), sim.quantity.tolist()))
        if len(ref) != len(got) or any(a[:5] != b[:5] or abs(a[5] - b[5]) > 1e-6 for a, b in zip(ref, got)):
            issues.add("trades_differ_from_reference")
    atr = data.cached(("atr", ATR_PERIOD), lambda: pine.atr(A.h, A.l, A.c, ATR_PERIOD))
    for t in range(len(sim.entry_idx)):
        k, e, x, d, why = int(sim.signal_idx[t]), int(sim.entry_ah[t]), int(sim.exit_ah[t]), int(sim.side[t]), \
            sim.exit_reason[t]
        # the leg live at the decision bar
        i = int(np.searchsorted(lg.conf, k, side="left")) - 1
        if p.trigger == "limit" and not sim.stressed:
            i = int(np.searchsorted(lg.conf, e, side="left")) - 1   # the order lives on the fill bar
        live_bar = e if (p.trigger == "limit" and not sim.stressed) else k
        if i < 0 or not (lg.conf[i] < live_bar <= lg.end[i]) or int(lg.d[i]) != d:
            issues.add("entry_not_at_level")
            continue
        ext, org = float(lg.ext[i]), float(lg.org[i])
        P = leg_level(d, ext, org, p.level)
        if abs(sim.entry_level[t] - P) > 1e-9 * max(1.0, abs(P)):
            issues.add("entry_not_at_level")
        ok = okL if d > 0 else okS
        if not ok[k]:
            issues.add("entry_without_trend")
        if not win[e] and not sim.stressed:
            issues.add("entry_outside_window")
        base = sim.entry_base[t]
        if p.trigger == "limit" and not sim.stressed:
            rule = min(A.o[e], P) if d > 0 else max(A.o[e], P)
            touched = A.l[e] <= P - tick if d > 0 else A.h[e] >= P + tick
            if not touched or abs(base - rule) > _EPS:
                issues.add("entry_fill_better_than_rule")
        elif abs(base - A.o[e]) > _EPS:
            issues.add("entry_fill_better_than_rule")
        if d * (sim.entry_px[t] - base) < -_EPS:
            issues.add("entry_fill_better_than_rule")
        stop = stop_price(p, d, ext, org, P, base, atr[k])
        if abs(sim.stop_level[t] - stop) > 1e-9 * max(1.0, abs(stop)):
            issues.add("stop_not_per_rule")
        tgt = target_price(p, d, ext, org, base, stop)
        if abs(sim.target_level[t] - tgt) > 1e-9 * max(1.0, abs(tgt)):
            issues.add("target_not_per_rule")
        if x < e:
            issues.add("exit_before_entry")
        if A.session[x] != A.session[e] or not A.is_rth[x]:
            issues.add("position_held_overnight")
        hit = (lambda j: A.l[j] <= stop) if d > 0 else (lambda j: A.h[j] >= stop)
        if why == STOP_EXIT:
            if not hit(x) or any(hit(j) for j in range(e, x)):
                issues.add("stop_exit_without_touch")
            rule = min(A.o[x], stop) if d > 0 else max(A.o[x], stop)
            if d * (rule - sim.exit_px[t]) < -_EPS:
                issues.add("stop_fill_better_than_rule")
        elif why == TARGET_EXIT:
            thru = A.h[x] >= tgt + tick if d > 0 else A.l[x] <= tgt - tick
            if not thru or hit(x):
                issues.add("target_exit_without_touch")
            rule = max(A.o[x], tgt) if d > 0 else min(A.o[x], tgt)
            if d * (rule - sim.exit_px[t]) < -_EPS:
                issues.add("target_fill_better_than_rule")
        else:   # eod_exit / forced_close
            if why == EOD_EXIT and not data.last_rth[x]:
                issues.add("eod_exit_not_at_session_close")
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


def _cut_data(bars: pl.DataFrame, frac: float | None) -> FBData:
    key = (id(bars), bars.height, frac)
    if key not in _CUTS:
        b = bars.sort("bar_open_ts")
        _CUTS[key] = FBData(b if frac is None else b.head(int(b.height * frac)))
    return _CUTS[key]


def truncation_invariance(
    bars: pl.DataFrame, cfg, *, exec_config: ExecutionConfig,
    cut_fracs: tuple[float, ...] = (0.35, 0.6, 0.85),
) -> list[str]:
    """Return a list of mismatch descriptions (empty = no look-ahead detected)."""
    eq0 = exec_config.starting_equity
    full = simulate_fb(_cut_data(bars, None), cfg, exec_config=exec_config, starting_equity=eq0)
    problems: list[str] = []
    for frac in cut_fracs:
        part = simulate_fb(_cut_data(bars, frac), cfg, exec_config=exec_config, starting_equity=eq0)
        done = ~part.forced_close
        k = int(done.sum())
        if k > len(full.entry_idx):
            problems.append(f"cut@{frac}: truncated run has more completed trades")
            continue
        for name in ("signal_idx", "entry_ah", "exit_ah", "quantity", "entry_px", "exit_px", "side", "stop_level"):
            a, b = getattr(part, name)[done], getattr(full, name)[:k]
            if not np.allclose(a, b, rtol=0, atol=1e-9, equal_nan=True):
                problems.append(f"cut@{frac}: {name} differs from full-data run")
                break
    return problems
