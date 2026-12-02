"""Stage 1 -- backtest integrity checks for the futures moving-average crossover backtester.

Two layers, as for the other families:
  * `check_sim_integrity` runs on EVERY config's simulation. The MAs, regimes and runs behind each
    trade are recomputed here independently (pandas ewm / rolling means and a pandas run labelling,
    not the backtester's polars code), then: the decision bar was in an armed run of the trade's side
    (started by a real cross, not disarmed by an earlier stop-out), the direction and ADX filters held,
    session-mode timing held, the entry filled on the next bar at an adverse price, the stop sits
    where the rule puts it, the exit was the first stop touch / the open after the first cross back /
    the session's last close (session mode only), nothing is held overnight in session mode, no
    overlap, no leverage, only the final trade may be forced, and (unstressed runs) no qualifying
    decision was skipped while flat.
  * `truncation_invariance`: re-run on data cut at several points; every trade completed before
    the cut must match the full-data run (empirical look-ahead test).
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import polars as pl

from src.strategies.ma_futures.backtest import CostModel, MAData, SimResult, as_params, simulate_ma
from src.strategies.ma_futures.config import ADX_PERIOD, ATR_PERIOD
from src.utils.config_models import ExecutionConfig

_EPS = 1e-9

CHECKS = ["regime_not_per_rule", "run_not_started_by_cross", "entry_in_disarmed_run", "direction_not_allowed",
          "adx_filter_not_met", "sep_filter_not_met", "entry_inside_last_entry_cutoff", "entry_not_next_bar",
          "entry_fill_better_than_market", "stop_not_per_rule", "stop_exit_without_touch",
          "stop_fill_better_than_rule", "exit_not_at_first_event", "cross_exit_not_per_rule",
          "eod_exit_not_at_session_close", "exit_fill_better_than_market", "exit_before_entry",
          "position_held_overnight", "overlapping_positions", "signal_not_taken", "position_exceeds_equity",
          "forced_close_not_final_trade", "commission_below_minimum"]


def _regime(close: np.ndarray, kind: str, fast: int, slow: int):
    """(regime with NaN in warm-up, run start and run end index per bar, armed flag per bar), via pandas."""
    s = pd.Series(close)
    if kind == "EMA":
        f = s.ewm(span=fast, adjust=False, min_periods=fast).mean()
        sl = s.ewm(span=slow, adjust=False, min_periods=slow).mean()
    else:
        f = s.rolling(fast, min_periods=fast).mean()
        sl = s.rolling(slow, min_periods=slow).mean()
    reg = np.sign(f - sl)                       # NaN in warm-up
    key = reg.fillna(99)
    grp = (key != key.shift()).cumsum()
    idx = pd.Series(np.arange(len(close)))
    start = idx.groupby(grp).transform("min").to_numpy()
    end = idx.groupby(grp).transform("max").to_numpy()
    prev = key.shift().to_numpy()
    armed = (start > 0) & (prev[start] != 99) & np.isin(key.to_numpy()[start], (1.0, -1.0))
    return reg.to_numpy(), start, end, armed, (f - sl).abs().to_numpy()


def _side_ok(direction: str, reg: np.ndarray) -> np.ndarray:
    return {"long": reg == 1, "short": reg == -1, "both": (reg == 1) | (reg == -1)}[direction]


def _sep_ok(p, data: MAData, sep: np.ndarray) -> np.ndarray:
    if p.min_sep_atr is None:
        return np.ones(len(sep), dtype=bool)
    # ATR from src/features/atr.py (unit-tested on its own); the MA gap is the pandas recomputation
    return np.nan_to_num(sep, nan=-1.0) >= p.min_sep_atr * np.nan_to_num(data.atr(ATR_PERIOD), nan=np.inf)


def _eligible(p, data: MAData, reg: np.ndarray, armed: np.ndarray, sep: np.ndarray) -> np.ndarray:
    ok = armed & _side_ok(p.direction, reg) & _sep_ok(p, data, sep)
    if p.min_adx is not None:
        a = data.adx(ADX_PERIOD)
        ok &= np.nan_to_num(a, nan=-1.0) >= p.min_adx
    if p.hold == "session":
        gap = (data.bar_open[data.sess_end] - data.bar_open).astype("timedelta64[m]").astype(np.int64)
        ok &= data.is_last | (gap >= p.last_entry_cutoff)
    return ok


def check_sim_integrity(sim: SimResult, data: MAData, exec_config: ExecutionConfig, cfg) -> list[str]:
    issues: set[str] = set()
    p = as_params(cfg)
    o, h, lo, c, n = data.open, data.high, data.low, data.close, data.n
    reg, start, end, armed, sep = _regime(c, p.ma_type, p.fast_length, p.slow_length)
    elig = _eligible(p, data, reg, armed, sep)
    sep_ok = _sep_ok(p, data, sep)
    atr14 = data.atr(ATR_PERIOD)  # src/features/atr.py is unit-tested on its own
    session = p.hold == "session"
    k_, e_, x_, d_ = sim.signal_idx, sim.entry_idx, sim.exit_idx, sim.side
    dead: set[int] = set()     # run starts disarmed by a stop-out
    cand = np.flatnonzero(elig)
    free = 0

    costs = CostModel.for_symbol(exec_config, p.symbol)
    eq = exec_config.starting_equity

    def affordable(kk: int) -> bool:
        """The entry the simulator would size at bar kk+1 buys at least one contract."""
        if kk + 1 >= n:
            return False
        dd = int(np.sign(reg[kk]))
        px = costs.fill(o[kk + 1], "buy" if dd > 0 else "sell")
        return costs.size(eq, px, px - data.price_adj[kk + 1]) > 0

    def first_cand(frm: int) -> int | None:
        """First eligible decision at or after frm, skipping disarmed runs and entries the account can't afford."""
        i = int(np.searchsorted(cand, frm))
        while i < len(cand):
            kk = int(cand[i])
            if int(start[kk]) in dead:
                i = int(np.searchsorted(cand, kk + 1))
                continue
            if not affordable(kk):
                i += 1
                continue
            return kk
        return None

    for t in range(len(e_)):
        k, e, x, d = int(k_[t]), int(e_[t]), int(x_[t]), int(d_[t])
        if not sim.stressed and first_cand(free) != k:
            issues.add("signal_not_taken")
        if reg[k] != d:
            issues.add("regime_not_per_rule")
        if not armed[k]:
            issues.add("run_not_started_by_cross")
        if int(start[k]) in dead:
            issues.add("entry_in_disarmed_run")
        if (p.direction == "long" and d < 0) or (p.direction == "short" and d > 0):
            issues.add("direction_not_allowed")
        if not sep_ok[k]:
            issues.add("sep_filter_not_met")
        if p.min_adx is not None and not (np.isfinite(data.adx(ADX_PERIOD)[k]) and data.adx(ADX_PERIOD)[k] >= p.min_adx):
            issues.add("adx_filter_not_met")
        if session:
            gap = (data.bar_open[data.sess_end[k]] - data.bar_open[k]).astype("timedelta64[m]").astype(np.int64)
            if not data.is_last[k] and gap < p.last_entry_cutoff:
                issues.add("entry_inside_last_entry_cutoff")
        if e < k + 1 or (not sim.stressed and e != k + 1) or (session and data.sess[e] != data.sess[k + 1]):
            issues.add("entry_not_next_bar")
        base = o[e]
        if abs(sim.entry_base[t] - base) > _EPS or d * (sim.entry_px[t] - base) < -_EPS:
            issues.add("entry_fill_better_than_market")
        stop = np.nan if p.stop_atr is None else base - d * p.stop_atr * atr14[e - 1]
        if not ((np.isnan(stop) and np.isnan(sim.stop_level[t])) or abs(sim.stop_level[t] - stop) <= 1e-9 * max(1.0, abs(stop))):
            issues.add("stop_not_per_rule")
        # first cross back at or after the entry bar
        j0 = e if reg[e] != d else int(end[e]) + 1
        L = int(data.sess_end[e]) if session else n - 1
        touch = (lambda j: lo[j] <= stop) if d > 0 else (lambda j: h[j] >= stop)
        why = sim.exit_reason[t]
        if x < e:
            issues.add("exit_before_entry")
        if np.isfinite(stop):
            for j in range(e, x + 1 if why in ("eod_exit", "forced_close") else x):
                if touch(j):
                    issues.add("exit_not_at_first_event")
                    break
        if why == "stop_exit":
            if not (np.isfinite(stop) and touch(x)) or x > min(j0, L):
                issues.add("stop_exit_without_touch")
            worst = min(o[x], stop) if d > 0 else max(o[x], stop)
            if d * (worst - sim.exit_px[t]) < -_EPS:
                issues.add("stop_fill_better_than_rule")
        elif why == "cross_exit":
            if x != j0 + 1 or j0 >= L:
                issues.add("cross_exit_not_per_rule")
            if d * (o[x] - sim.exit_px[t]) < -_EPS:
                issues.add("exit_fill_better_than_market")
        else:  # eod_exit / forced_close
            if x != L or j0 < L or (why == "eod_exit" and not session):
                issues.add("eod_exit_not_at_session_close")
            if d * (c[x] - sim.exit_px[t]) < -_EPS:
                issues.add("exit_fill_better_than_market")
        if session and data.sess[x] != data.sess[e]:
            issues.add("position_held_overnight")
        if why == "stop_exit" and reg[x] == d and start[x] == start[k]:
            dead.add(int(start[k]))
        free = x - 1 if why == "cross_exit" else x
        eq += float(sim.realized_pnl[t])

    if len(e_) and not sim.stressed and not sim.forced_close[-1]:
        nxt = first_cand(free)
        if nxt is not None and nxt + 1 < n:
            issues.add("signal_not_taken")
    if len(e_) > 1:
        prev_cross = sim.exit_reason[:-1] == "cross_exit"
        if ((e_[1:] < x_[:-1]) | ((e_[1:] == x_[:-1]) & ~prev_cross)).any():
            issues.add("overlapping_positions")
    eq_before = exec_config.starting_equity + np.concatenate([[0.0], np.cumsum(sim.realized_pnl)[:-1]])
    raw_entry = sim.entry_px - data.price_adj[e_] if len(e_) else np.array([])
    if len(e_) and (sim.quantity * raw_entry + sim.entry_commission > eq_before + 1e-6).any():
        issues.add("position_exceeds_equity")
    if len(e_) and sim.forced_close[:-1].any():
        issues.add("forced_close_not_final_trade")
    if len(e_) and (sim.entry_commission < exec_config.commission_minimum - _EPS).any():
        issues.add("commission_below_minimum")
    return [x for x in CHECKS if x in issues]


def truncation_invariance(
    bars: pl.DataFrame, cfg, *, exec_config: ExecutionConfig,
    cut_fracs: tuple[float, ...] = (0.35, 0.6, 0.85),
) -> list[str]:
    """Return a list of mismatch descriptions (empty = no look-ahead detected)."""
    bars = bars.sort("bar_open_ts")
    eq0 = exec_config.starting_equity
    full = simulate_ma(MAData(bars), cfg, exec_config=exec_config, starting_equity=eq0)
    problems: list[str] = []
    for frac in cut_fracs:
        cut = int(bars.height * frac)
        part = simulate_ma(MAData(bars.head(cut)), cfg, exec_config=exec_config, starting_equity=eq0)
        done = ~part.forced_close
        k = int(done.sum())
        if k > len(full.entry_idx):
            problems.append(f"cut@{frac}: truncated run has more completed trades")
            continue
        for name in ("signal_idx", "entry_idx", "exit_idx", "quantity", "entry_px", "exit_px", "side",
                     "stop_level"):
            a, b = getattr(part, name)[done], getattr(full, name)[:k]
            if not np.allclose(a, b, rtol=0, atol=1e-9, equal_nan=True):
                problems.append(f"cut@{frac}: {name} differs from full-data run")
                break
    return problems
