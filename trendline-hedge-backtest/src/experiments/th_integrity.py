"""Stage 1 -- backtest integrity checks for the Trendline Hedge backtester.

Two layers, as for the other families:
  * `check_sim_integrity` runs on EVERY config's simulation. The trades are re-derived by an
    independent bar-by-bar reference loop (`reference_trades`: open -> pending exit -> intrabar stop
    -> session close / exit signal -> entries, one bar at a time, written separately from the
    simulator's vectorised exit search), then compared trade by trade. On top: every decision was a
    qualifying signal of its setup at that bar, Donchian won same-bar ties, the fill was the next
    bar's open at an adverse price inside the setup's window, the stop sits where the rule puts it,
    stop exits touched the stop and fill no better than the rule, signal exits are the open after
    the exit signal, session exits are the session's last close, nothing is held overnight, no
    overlap, no leverage, only the final trade may be forced.
    The indicator ports themselves (SAT lines, RSI trendlines, Donchian trendlines, Chandelier) are
    checked by hand-worked unit tests (tests/unit/test_trendline_hedge.py), not re-implemented here.
  * `truncation_invariance`: re-run on data cut at several points; every trade completed before the
    cut must match the full-data run (empirical look-ahead test, which also covers the indicators).
"""

from __future__ import annotations

import math

import numpy as np
import polars as pl

from src.strategies.trendline_hedge.backtest import (
    DONCHIAN,
    EOD_EXIT,
    FORCED,
    SIGNAL_EXIT,
    STOP_EXIT,
    TWOWAY,
    CostModel,
    SimResult,
    THData,
    as_params,
    signals,
    simulate_th,
)
from src.utils.config_models import ExecutionConfig

_EPS = 1e-9

CHECKS = ["trades_differ_from_reference", "entry_without_signal", "priority_not_per_rule", "setup_not_allowed",
          "direction_not_allowed", "entry_not_next_bar", "entry_outside_window", "entry_fill_better_than_market",
          "stop_not_per_rule", "stop_exit_without_touch", "stop_fill_better_than_rule", "signal_exit_not_per_rule",
          "eod_exit_not_at_session_close", "exit_fill_better_than_market", "exit_before_entry",
          "position_held_overnight", "overlapping_positions", "position_exceeds_equity",
          "forced_close_not_final_trade", "commission_below_minimum"]


def reference_trades(data: THData, p, exec_config: ExecutionConfig, starting_equity: float) -> list[tuple]:
    """Bar-by-bar reference: [(decision bar, entry bar, exit bar, side, setup, reason, qty)] (all-hours)."""
    sig = signals(data, p)
    A = data.A
    costs = CostModel.for_symbol(exec_config, p.symbol)
    out = []
    pos = None              # [k, e, d, setup, stop, qty, fill_px]
    pending = False
    equity = starting_equity
    relevant = np.flatnonzero(A.is_rth | data.fill_ok)

    def close(x, why, raw):
        nonlocal pos, equity, pending
        k, e, d, setup, stop, qty, fill_px = pos
        px = costs.fill(raw, "sell" if d > 0 else "buy", stop=why == STOP_EXIT)
        equity += d * (px - fill_px) * qty - 2 * costs.commission(qty)
        out.append((k, e, x, d, setup, why, qty))
        pos, pending = None, False

    for k in relevant:
        k = int(k)
        if pos is not None and pending:
            close(k, SIGNAL_EXIT, A.o[k])
        if pos is not None and k >= pos[1] and math.isfinite(pos[4]):
            d, stop = pos[2], pos[4]
            if (A.l[k] <= stop) if d > 0 else (A.h[k] >= stop):
                close(k, STOP_EXIT, min(A.o[k], stop) if d > 0 else max(A.o[k], stop))
        if pos is not None and k >= pos[1]:
            if data.last_rth[k]:
                close(k, FORCED if k == A.n - 1 else EOD_EXIT, A.c[k])
            elif not pending:
                d, setup = pos[2], pos[3]
                hit = sig.dn_exit[k] if setup == DONCHIAN else (sig.tw_exit_long[k] if d > 0 else sig.tw_exit_short[k])
                pending = bool(hit)
        if pos is not None:
            continue
        if sig.dn_long[k]:
            setup, d = DONCHIAN, 1
        elif sig.tw_long[k]:
            setup, d = TWOWAY, 1
        elif sig.tw_short[k]:
            setup, d = TWOWAY, -1
        else:
            continue
        e = k + 1
        base = A.o[e]
        fill_px = costs.fill(base, "buy" if d > 0 else "sell")
        stop = math.nan
        if p.stop_atr is not None:
            a = sig.atr[k]
            if not (math.isfinite(a) and a > 0):
                continue
            stop = base - d * p.stop_atr * a
        qty = costs.size(equity, fill_px, fill_px - A.price_adj[e])
        if qty <= 0:
            continue
        pos = [k, e, d, setup, stop, qty, fill_px]
        pending = False
    return out


def check_sim_integrity(sim: SimResult, data: THData, exec_config: ExecutionConfig, cfg) -> list[str]:
    issues: set[str] = set()
    p = as_params(cfg)
    sig = signals(data, p)
    A = data.A
    if not sim.stressed:
        ref = reference_trades(data, p, exec_config, exec_config.starting_equity)
        got = list(zip(sim.signal_idx.tolist(), sim.entry_ah.tolist(), sim.exit_ah.tolist(), sim.side.tolist(),
                       sim.setup.tolist(), sim.exit_reason.tolist(), sim.quantity.tolist()))
        if len(ref) != len(got) or any(a[:6] != b[:6] or abs(a[6] - b[6]) > 1e-6 for a, b in zip(ref, got)):
            issues.add("trades_differ_from_reference")
    for t in range(len(sim.entry_idx)):
        k, e, x = int(sim.signal_idx[t]), int(sim.entry_ah[t]), int(sim.exit_ah[t])
        d, setup, why = int(sim.side[t]), sim.setup[t], sim.exit_reason[t]
        if setup == DONCHIAN:
            if not sig.dn_long[k] or d != 1:
                issues.add("entry_without_signal")
            if not p.uses_donchian:
                issues.add("setup_not_allowed")
        else:
            if not (sig.tw_long[k] if d > 0 else sig.tw_short[k]):
                issues.add("entry_without_signal")
            if sig.dn_long[k]:
                issues.add("priority_not_per_rule")
            if not p.uses_twoway:
                issues.add("setup_not_allowed")
            if d < 0 and p.tw_direction == "long":
                issues.add("direction_not_allowed")
        if e < k + 1 or (not sim.stressed and e != k + 1) or not A.is_rth[e] or A.session[e] != A.session[k + 1]:
            issues.add("entry_not_next_bar")
        fo, tc = data.from_open[k + 1], data.to_close[k + 1]   # the window is judged on the decision's fill bar
        if fo < 0 or (setup == TWOWAY and fo >= p.tw_cutoff) or (setup == DONCHIAN and tc <= p.dn_last_entry):
            issues.add("entry_outside_window")
        base = A.o[e]
        if abs(sim.entry_base[t] - base) > _EPS or d * (sim.entry_px[t] - base) < -_EPS:
            issues.add("entry_fill_better_than_market")
        stop = math.nan if p.stop_atr is None else base - d * p.stop_atr * sig.atr[k]
        sl = sim.stop_level[t]
        if not ((math.isnan(stop) and math.isnan(sl)) or abs(sl - stop) <= 1e-9 * max(1.0, abs(stop))):
            issues.add("stop_not_per_rule")
        if x < e:
            issues.add("exit_before_entry")
        if A.session[x] != A.session[e] or not A.is_rth[x]:
            issues.add("position_held_overnight")
        touch = (lambda j: A.l[j] <= stop) if d > 0 else (lambda j: A.h[j] >= stop)
        if why == STOP_EXIT:
            if not (math.isfinite(stop) and touch(x)) or any(touch(j) for j in range(e, x)):
                issues.add("stop_exit_without_touch")
            worst = min(A.o[x], stop) if d > 0 else max(A.o[x], stop)
            if d * (worst - sim.exit_px[t]) < -_EPS:
                issues.add("stop_fill_better_than_rule")
        elif why == SIGNAL_EXIT:
            X = sig.dn_exit if setup == DONCHIAN else (sig.tw_exit_long if d > 0 else sig.tw_exit_short)
            if not X[x - 1] or x - 1 < e or X[e:x - 1].any() or data.last_rth[x - 1]:
                issues.add("signal_exit_not_per_rule")
            if d * (A.o[x] - sim.exit_px[t]) < -_EPS:
                issues.add("exit_fill_better_than_market")
        else:   # eod_exit / forced_close
            if not data.last_rth[x] and why == EOD_EXIT:
                issues.add("eod_exit_not_at_session_close")
            if d * (A.c[x] - sim.exit_px[t]) < -_EPS:
                issues.add("exit_fill_better_than_market")
    e_, x_ = sim.entry_ah, sim.exit_ah
    if len(e_) > 1:
        # flat at a close only: the next decision is at or after the previous exit bar
        if (sim.signal_idx[1:] < x_[:-1]).any() or (e_[1:] <= x_[:-1]).any():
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


def _cut_data(bars: pl.DataFrame, frac: float | None) -> THData:
    key = (id(bars), bars.height, frac)
    if key not in _CUTS:
        b = bars.sort("bar_open_ts")
        _CUTS[key] = THData(b if frac is None else b.head(int(b.height * frac)))
    return _CUTS[key]


def truncation_invariance(
    bars: pl.DataFrame, cfg, *, exec_config: ExecutionConfig,
    cut_fracs: tuple[float, ...] = (0.35, 0.6, 0.85),
) -> list[str]:
    """Return a list of mismatch descriptions (empty = no look-ahead detected). The full and cut
    data objects are shared across calls on the same frame, so sampled configs reuse indicators."""
    eq0 = exec_config.starting_equity
    full = simulate_th(_cut_data(bars, None), cfg, exec_config=exec_config, starting_equity=eq0)
    problems: list[str] = []
    for frac in cut_fracs:
        part = simulate_th(_cut_data(bars, frac), cfg, exec_config=exec_config, starting_equity=eq0)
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
