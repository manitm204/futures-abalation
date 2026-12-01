"""Stage 1 -- backtest integrity checks for the intraday Donchian futures backtester.

Two layers, as for the other families (cb_integrity.py, nb_integrity.py):
  * `check_sim_integrity` runs on EVERY config's simulation. The channel, ATR buffer, trend EMA,
    session open, volume average and trailing exit channel behind each trade are recomputed here
    independently (numpy sliding windows and pandas, not the backtester's polars code), then:
    the decision was a first close beyond the channel built from earlier bars only, every filter
    held, the entry filled on the next bar of the SAME session at an adverse price, the stop /
    target sit where the rules put them, the exit was the first touch of the protective level or
    target (protective first on a bar touching both), session-close exits filled at the last
    close, nothing is held overnight, no overlap, the daily cap held, no leverage, and only the
    final trade may be forced.
  * `truncation_invariance`: re-run on data cut at several points; every trade completed before
    the cut must match the full-data run (empirical look-ahead test).
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import polars as pl
from numpy.lib.stride_tricks import sliding_window_view

from src.strategies.donchian_futures.backtest import DNData, SimResult, as_params, simulate_donchian
from src.strategies.donchian_futures.config import ATR_PERIOD, VOL_AVG_BARS, entry_window_floor, trend_ema_span
from src.utils.config_models import ExecutionConfig

_EPS = 1e-9

CHECKS = ["channel_not_from_prior_bars", "not_first_close_beyond_channel", "direction_not_allowed",
          "entry_against_trend", "entry_against_day_bias", "volume_filter_not_met",
          "entry_outside_window", "entry_inside_last_entry_cutoff", "daily_trade_cap_exceeded",
          "entry_not_next_bar_same_session", "exit_before_entry", "position_held_overnight",
          "entry_fill_better_than_market", "stop_not_per_rule", "target_not_per_rule",
          "protective_exit_without_touch", "protective_fill_better_than_rule",
          "target_exit_without_touch", "target_fill_better_than_rule", "target_taken_when_stop_touched",
          "exit_not_at_first_touch", "eod_exit_not_at_session_close", "exit_fill_better_than_market",
          "overlapping_positions", "position_exceeds_equity", "forced_close_not_final_trade",
          "commission_below_minimum"]


def _prior(x: np.ndarray, w: int, fn) -> np.ndarray:
    """fn over bars k-w .. k-1 (bar k excluded); NaN while fewer than w earlier bars exist."""
    out = np.full(len(x), np.nan)
    if len(x) > w:
        out[w:] = fn(sliding_window_view(x, w), axis=1)[:-1]
    return out


def check_sim_integrity(sim: SimResult, data: DNData, exec_config: ExecutionConfig, cfg) -> list[str]:
    issues: set[str] = set()
    if len(sim.entry_idx) == 0:
        return []
    p = as_params(cfg)
    o, h, lo, c = data.open, data.high, data.low, data.close
    N = p.channel_lookback
    up_ch, lo_ch = _prior(h, N, np.max), _prior(lo, N, np.min)
    atr14 = data.atr(ATR_PERIOD)  # src/features/atr.py is unit-tested on its own
    span = trend_ema_span(p.trend_filter)
    ema = (None if span is None else
           pd.Series(c).ewm(span=span, adjust=False, min_periods=span).mean().to_numpy())
    vavg = _prior(data.volume, VOL_AVG_BARS, np.mean)
    M = p.exit_lookback
    tr_lo = _prior(lo, M, np.min) if M else None
    tr_hi = _prior(h, M, np.max) if M else None
    k_, e_, x_, d_ = sim.signal_idx, sim.entry_idx, sim.exit_idx, sim.side
    entered_sess: list[int] = []
    ny = pd.DatetimeIndex(data.bar_open[k_]).tz_localize("UTC").tz_convert("America/New_York")
    close_min = ny.hour.to_numpy() * 60 + ny.minute.to_numpy() + data.tf_minutes

    def beyond(j: int, d: int) -> bool:
        if j < 0 or not np.isfinite(up_ch[j]) or not np.isfinite(atr14[j]):
            return False
        return bool(c[j] > up_ch[j] + p.buffer_atr * atr14[j]) if d > 0 else \
            bool(c[j] < lo_ch[j] - p.buffer_atr * atr14[j])

    for t in range(len(e_)):
        k, e, x, d = int(k_[t]), int(e_[t]), int(x_[t]), int(d_[t])
        if not beyond(k, d):
            issues.add("channel_not_from_prior_bars")
        if beyond(k - 1, d):
            issues.add("not_first_close_beyond_channel")
        if p.direction == "long" and d < 0 or p.direction == "short" and d > 0:
            issues.add("direction_not_allowed")
        if ema is not None and not (np.isfinite(ema[k]) and (c[k] > ema[k] if d > 0 else c[k] < ema[k])):
            issues.add("entry_against_trend")
        so = o[int(data.sess_start[k])]
        if p.day_bias == "with_day" and not (c[k] > so if d > 0 else c[k] < so):
            issues.add("entry_against_day_bias")
        if p.vol_mult is not None and not (np.isfinite(vavg[k]) and data.volume[k] >= p.vol_mult * vavg[k]):
            issues.add("volume_filter_not_met")
        if close_min[t] < entry_window_floor(p.entry_window, int(data.tod[int(data.sess_start[k])])):
            issues.add("entry_outside_window")
        gap = (data.bar_open[data.sess_end[k]] - data.bar_open[k]).astype("timedelta64[m]").astype(np.int64)
        if data.is_last[k] or gap < p.last_entry_cutoff:
            issues.add("entry_inside_last_entry_cutoff")
        if p.max_trades_day == 1 and int(data.sess[k]) in entered_sess:
            issues.add("daily_trade_cap_exceeded")
        entered_sess.append(int(data.sess[k]))
        if e < k + 1 or data.sess[e] != data.sess[k]:
            issues.add("entry_not_next_bar_same_session")
        base = o[e]
        if abs(sim.entry_base[t] - base) > _EPS or d * (sim.entry_px[t] - base) < -_EPS:
            issues.add("entry_fill_better_than_market")
        stop = (0.5 * (up_ch[k] + lo_ch[k]) if p.stop_atr is None else base - d * p.stop_atr * atr14[e - 1])
        if not abs(sim.stop_level[t] - stop) <= 1e-9 * max(1.0, abs(stop)):
            issues.add("stop_not_per_rule")
        risk = d * (base - stop)
        tgt = sim.target_level[t]
        if p.target_r is None:
            if np.isfinite(tgt):
                issues.add("target_not_per_rule")
        elif not abs(tgt - (base + d * p.target_r * risk)) <= 1e-9 * max(1.0, abs(base)):
            issues.add("target_not_per_rule")

        def level(j: int) -> float:
            if not M:
                return stop
            t_ = tr_lo[j] if d > 0 else tr_hi[j]
            if not np.isfinite(t_):
                return stop
            return max(stop, t_) if d > 0 else min(stop, t_)

        prot_hit = (lambda j: lo[j] <= level(j)) if d > 0 else (lambda j: h[j] >= level(j))
        tgt_hit = (lambda j: bool(np.isfinite(tgt) and (h[j] >= tgt if d > 0 else lo[j] <= tgt)))
        for j in range(e, x):
            if prot_hit(j) or tgt_hit(j):
                issues.add("exit_not_at_first_touch")
                break
        why = sim.exit_reason[t]
        if why in ("stop_exit", "trail_exit"):
            lv = level(x)
            if not prot_hit(x) or abs(sim.exit_level[t] - lv) > 1e-9 * max(1.0, abs(lv)):
                issues.add("protective_exit_without_touch")
            worst = min(o[x], lv) if d > 0 else max(o[x], lv)
            if d * (worst - sim.exit_px[t]) < -_EPS:
                issues.add("protective_fill_better_than_rule")
        elif why == "target_exit":
            if not tgt_hit(x):
                issues.add("target_exit_without_touch")
            if prot_hit(x):
                issues.add("target_taken_when_stop_touched")
            best = max(o[x], tgt) if d > 0 else min(o[x], tgt)
            if d * (best - sim.exit_px[t]) < -_EPS:
                issues.add("target_fill_better_than_rule")
        else:  # eod_exit / forced_close
            if x != data.sess_end[e] or prot_hit(x) or tgt_hit(x):
                issues.add("eod_exit_not_at_session_close")
            if d * (c[x] - sim.exit_px[t]) < -_EPS:
                issues.add("exit_fill_better_than_market")
        if x < e:
            issues.add("exit_before_entry")
        if data.sess[x] != data.sess[e]:
            issues.add("position_held_overnight")

    if len(e_) > 1 and (e_[1:] <= x_[:-1]).any():
        issues.add("overlapping_positions")
    eq_before = exec_config.starting_equity + np.concatenate([[0.0], np.cumsum(sim.realized_pnl)[:-1]])
    raw_entry = sim.entry_px - data.price_adj[e_]
    if (sim.quantity * raw_entry + sim.entry_commission > eq_before + 1e-6).any():
        issues.add("position_exceeds_equity")
    if sim.forced_close[:-1].any():
        issues.add("forced_close_not_final_trade")
    if (sim.entry_commission < exec_config.commission_minimum - _EPS).any():
        issues.add("commission_below_minimum")
    return [x for x in CHECKS if x in issues]


def truncation_invariance(
    bars: pl.DataFrame, cfg, *, exec_config: ExecutionConfig,
    cut_fracs: tuple[float, ...] = (0.35, 0.6, 0.85),
) -> list[str]:
    """Return a list of mismatch descriptions (empty = no look-ahead detected)."""
    bars = bars.sort("bar_open_ts")
    eq0 = exec_config.starting_equity
    full = simulate_donchian(DNData(bars), cfg, exec_config=exec_config, starting_equity=eq0)
    problems: list[str] = []
    for frac in cut_fracs:
        cut = int(bars.height * frac)
        part = simulate_donchian(DNData(bars.head(cut)), cfg, exec_config=exec_config, starting_equity=eq0)
        done = ~part.forced_close
        k = int(done.sum())
        if k > len(full.entry_idx):
            problems.append(f"cut@{frac}: truncated run has more completed trades")
            continue
        for name in ("signal_idx", "entry_idx", "exit_idx", "quantity", "entry_px", "exit_px", "side",
                     "stop_level"):
            a, b = getattr(part, name)[done], getattr(full, name)[:k]
            if not np.allclose(a, b, rtol=0, atol=1e-9):
                problems.append(f"cut@{frac}: {name} differs from full-data run")
                break
    return problems
