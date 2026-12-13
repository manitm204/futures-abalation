"""Stage 1 -- backtest integrity checks for the Linreg & Trendlines backtester.

Two layers, as for the other families:
  * `check_sim_integrity` runs on EVERY config's simulation. The trades are re-derived by an
    independent bar-by-bar reference loop (`reference_trades`: open -> pending exit -> intrabar stop
    -> session close / exit signal -> entries, one bar at a time, written separately from the
    simulator's vectorised exit search), then compared trade by trade. On top: every decision was a
    qualifying signal at that bar with the right entry label, long only, the fill was the next bar's
    open at an adverse price inside the window, the stop sits where the rule puts it, stop exits touched
    the stop and fill no better than the rule, signal exits are the open after the exit signal, session
    exits are the session's last close, nothing is held overnight, no overlap, no leverage, only the
    final trade may be forced.
    The indicator ports (regression channel, ParkF trendlines, VWAP, Donchian state) are checked against
    literal Pine-loop translations by tests/unit/test_linreg_trendlines.py, not re-implemented here.
  * `truncation_invariance`: re-run on data cut at several points; every trade completed before the
    cut must match the full-data run (empirical look-ahead test, which also covers the indicators).
"""

from __future__ import annotations

import math

import numpy as np
import polars as pl

from src.strategies.linreg_trendlines.backtest import (
    EOD_EXIT,
    FORCED,
    LINREG,
    SIGNAL_EXIT,
    STOP_EXIT,
    TRENDLINE,
    CostModel,
    LTData,
    SimResult,
    as_params,
    signals,
    simulate_lt,
)
from src.utils.config_models import ExecutionConfig

_EPS = 1e-9

CHECKS = ["trades_differ_from_reference", "entry_without_signal", "label_not_per_rule", "setup_not_allowed",
          "direction_not_allowed", "entry_not_next_bar", "entry_outside_window", "entry_fill_better_than_market",
          "stop_not_per_rule", "stop_exit_without_touch", "stop_fill_better_than_rule", "signal_exit_not_per_rule",
          "eod_exit_not_at_session_close", "exit_fill_better_than_market", "exit_before_entry",
          "position_held_overnight", "overlapping_positions", "position_exceeds_equity",
          "forced_close_not_final_trade", "commission_below_minimum"]


def reference_trades(data: LTData, p, exec_config: ExecutionConfig, starting_equity: float) -> list[tuple]:
    """Bar-by-bar reference: [(decision bar, entry bar, exit bar, side, setup, reason, qty)] (all-hours)."""
    sig = signals(data, p)
    A = data.A
    costs = CostModel.for_symbol(exec_config, p.symbol)
    out = []
    pos = None              # [k, e, setup, stop, qty, fill_px]
    pending = False
    equity = starting_equity
    relevant = np.flatnonzero(A.is_rth | data.fill_ok)

    def close(x, why, raw):
        nonlocal pos, equity, pending
        k, e, setup, stop, qty, fill_px = pos
        px = costs.fill(raw, "sell", stop=why == STOP_EXIT)
        equity += (px - fill_px) * qty - 2 * costs.commission(qty)
        out.append((k, e, x, 1, setup, why, qty))
        pos, pending = None, False

    for k in relevant:
        k = int(k)
        if pos is not None and pending:
            close(k, SIGNAL_EXIT, A.o[k])
        if pos is not None and k >= pos[1] and math.isfinite(pos[3]):
            stop = pos[3]
            if A.l[k] <= stop:
                close(k, STOP_EXIT, min(A.o[k], stop))
        if pos is not None and k >= pos[1]:
            if data.last_rth[k]:
                close(k, FORCED if k == A.n - 1 else EOD_EXIT, A.c[k])
            elif not pending:
                pending = bool(sig.exit[k])
        if pos is not None:
            continue
        if not sig.long[k]:
            continue
        setup = LINREG if sig.lr[k] else TRENDLINE
        e = k + 1
        base = A.o[e]
        fill_px = costs.fill(base, "buy")
        stop = math.nan
        if p.stop_atr is not None:
            a = sig.atr[k]
            if not (math.isfinite(a) and a > 0):
                continue
            stop = base - p.stop_atr * a
        qty = costs.size(equity, fill_px, fill_px - A.price_adj[e])
        if qty <= 0:
            continue
        pos = [k, e, setup, stop, qty, fill_px]
        pending = False
    return out


def check_sim_integrity(sim: SimResult, data: LTData, exec_config: ExecutionConfig, cfg) -> list[str]:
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
        if not sig.long[k]:
            issues.add("entry_without_signal")
        if (setup == LINREG) != bool(sig.lr[k]):
            issues.add("label_not_per_rule")
        if (setup == LINREG and not p.uses_linreg) or (setup == TRENDLINE and not p.uses_trendline):
            issues.add("setup_not_allowed")
        if d != 1:
            issues.add("direction_not_allowed")
        if e < k + 1 or (not sim.stressed and e != k + 1) or not A.is_rth[e] or A.session[e] != A.session[k + 1]:
            issues.add("entry_not_next_bar")
        fo, tc = data.from_open[k + 1], data.to_close[k + 1]   # the window is judged on the decision's fill bar
        if fo < 0 or tc <= p.last_entry:
            issues.add("entry_outside_window")
        base = A.o[e]
        if abs(sim.entry_base[t] - base) > _EPS or (sim.entry_px[t] - base) < -_EPS:
            issues.add("entry_fill_better_than_market")
        stop = math.nan if p.stop_atr is None else base - p.stop_atr * sig.atr[k]
        sl = sim.stop_level[t]
        if not ((math.isnan(stop) and math.isnan(sl)) or abs(sl - stop) <= 1e-9 * max(1.0, abs(stop))):
            issues.add("stop_not_per_rule")
        if x < e:
            issues.add("exit_before_entry")
        if A.session[x] != A.session[e] or not A.is_rth[x]:
            issues.add("position_held_overnight")
        if why == STOP_EXIT:
            if not (math.isfinite(stop) and A.l[x] <= stop) or any(A.l[j] <= stop for j in range(e, x)):
                issues.add("stop_exit_without_touch")
            if min(A.o[x], stop) - sim.exit_px[t] < -_EPS:
                issues.add("stop_fill_better_than_rule")
        elif why == SIGNAL_EXIT:
            if not sig.exit[x - 1] or x - 1 < e or sig.exit[e:x - 1].any() or data.last_rth[x - 1]:
                issues.add("signal_exit_not_per_rule")
            if A.o[x] - sim.exit_px[t] < -_EPS:
                issues.add("exit_fill_better_than_market")
        else:   # eod_exit / forced_close
            if not data.last_rth[x] and why == EOD_EXIT:
                issues.add("eod_exit_not_at_session_close")
            if A.c[x] - sim.exit_px[t] < -_EPS:
                issues.add("exit_fill_better_than_market")
    e_, x_ = sim.entry_ah, sim.exit_ah
    if len(e_) > 1:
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


def _cut_data(bars: pl.DataFrame, frac: float | None) -> LTData:
    key = (id(bars), bars.height, frac)
    if key not in _CUTS:
        b = bars.sort("bar_open_ts")
        _CUTS[key] = LTData(b if frac is None else b.head(int(b.height * frac)))
    return _CUTS[key]


def truncation_invariance(
    bars: pl.DataFrame, cfg, *, exec_config: ExecutionConfig,
    cut_fracs: tuple[float, ...] = (0.35, 0.6, 0.85),
) -> list[str]:
    """Return a list of mismatch descriptions (empty = no look-ahead detected)."""
    eq0 = exec_config.starting_equity
    full = simulate_lt(_cut_data(bars, None), cfg, exec_config=exec_config, starting_equity=eq0)
    problems: list[str] = []
    for frac in cut_fracs:
        part = simulate_lt(_cut_data(bars, frac), cfg, exec_config=exec_config, starting_equity=eq0)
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
