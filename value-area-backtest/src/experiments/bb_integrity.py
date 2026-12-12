"""Stage 1 -- backtest integrity checks for the Bollinger Band backtester.

Two layers, as for the other families:
  * `check_sim_integrity` runs on EVERY config's simulation. The trades are re-derived by an
    independent bar-by-bar reference loop (`reference_trades`: pending exit / pending entry at the open ->
    stop inside the bar -> session close -> band exit decision -> entry decision, one bar at a time, with
    the setup's event re-detected from the raw close-vs-band comparisons of the day-session bars seen so
    far, written separately from the simulator's vectorised signal arrays and exit scans), then compared
    trade by trade. On top: every entry follows a decision bar that shows the setup's event with the
    filter holding, fills at the next open inside the entry window; the stop sits where the rule puts it;
    stop exits touched the stop (and nothing before did), band exits follow a bar whose close met the exit
    rule and fill at the next open, session exits are the session's last close; nothing is held overnight,
    no overlap, no leverage, only the final trade may be forced.
    The bands themselves (population SD, the width-matched control bands) are checked against literal
    loops by tests/unit/test_bollinger.py.
  * `truncation_invariance`: re-run on data cut at several points; every trade completed before the
    cut must match the full-data run (empirical look-ahead test, which also covers the bands).
"""

from __future__ import annotations

import math

import numpy as np
import polars as pl

from src.strategies.bollinger.backtest import (
    EOD_EXIT,
    FORCED,
    SIGNAL_EXIT,
    STOP_EXIT,
    BBData,
    CostModel,
    SimResult,
    as_params,
    atr_stop,
    bands,
    filter_ok,
    simulate_bb,
)
from src.utils.config_models import ExecutionConfig

_EPS = 1e-9

CHECKS = ["trades_differ_from_reference", "entry_without_signal", "entry_without_filter", "entry_outside_window",
          "entry_fill_not_next_open", "stop_not_per_rule", "stop_exit_without_touch", "stop_fill_better_than_rule",
          "signal_exit_without_signal", "signal_exit_not_next_open", "eod_exit_not_at_session_close",
          "exit_before_entry", "position_held_overnight", "overlapping_positions", "position_exceeds_equity",
          "forced_close_not_final_trade", "commission_below_minimum"]


def _side_of(p, above: bool, below: bool, prev: tuple[bool, bool], prev2: tuple[bool, bool]) -> int:
    """The setup's event at a day-session close: +1 long, -1 short, 0 none. `prev` / `prev2` are
    (above, below) of the one / two day-session bars before (False, False when there is none)."""
    if p.trigger == "close":
        up_ev, dn_ev = above and not prev[0], below and not prev[1]
    elif p.trigger == "close2":
        up_ev = above and prev[0] and not prev2[0]
        dn_ev = below and prev[1] and not prev2[1]
    else:   # reentry: the bar before closed outside, this one closes back on or inside the band
        return 0
    if p.mode == "break":
        return 1 if up_ev else (-1 if dn_ev else 0)
    return 1 if dn_ev else (-1 if up_ev else 0)


def _exit_hit(p, d: int, c: float, mid: float, up: float, lo: float) -> bool:
    if p.exit == "eod":
        return False
    if p.exit == "mid":
        lvl = mid
        want_up = (d > 0) == (p.mode == "fade")
    else:   # opposite
        lvl = (up if d > 0 else lo) if p.mode == "fade" else (lo if d > 0 else up)
        want_up = (d > 0) == (p.mode == "fade")
    if not math.isfinite(lvl):
        return False
    return c >= lvl if want_up else c <= lvl


def reference_trades(data: BBData, p, exec_config: ExecutionConfig, starting_equity: float) -> list[tuple]:
    """Bar-by-bar reference: [(decision bar, entry bar, exit bar, side, reason, qty)] (all-hours indices)."""
    A = data.A
    N = A.n
    mid, up, lo = bands(data, p)
    okL, okS = filter_ok(data, p)
    win = data.window(p.last_entry)
    atr = atr_stop(data)
    costs = CostModel.for_symbol(exec_config, p.symbol)
    out: list[tuple] = []
    equity = starting_equity
    pos = None                 # dict while in a position
    pending_entry = None       # (decision bar, side)
    pending_exit = False
    last_exit = 0              # decisions allowed from this bar on
    prev = prev2 = (False, False)   # (above, below) of the previous / second-previous day-session bar
    r = -1                          # day-session bar counter
    last_out = {1: None, -1: None}  # pullback: day-session counter of the last close above (1) / below (-1)
    touched = {1: False, -1: False} # pullback: a mid touch since that close

    def close(x, why, raw):
        nonlocal pos, equity, last_exit
        d = pos["d"]
        px = costs.fill(raw, "sell" if d > 0 else "buy", stop=why == STOP_EXIT)
        equity += d * (px - pos["fill"]) * pos["qty"] - 2 * costs.commission(pos["qty"])
        out.append((pos["k"], pos["e"], x, d, why, pos["qty"]))
        pos = None
        last_exit = x

    for t in range(N):
        # a) fills at this bar's open
        if pending_exit:
            pending_exit = False
            close(t, SIGNAL_EXIT, A.o[t])
        if pending_entry is not None:
            k, d = pending_entry
            pending_entry = None
            base = A.o[t]
            stop = base - d * p.stop_atr * atr[k]
            if math.isfinite(stop) and d * (base - stop) > 0:
                fill_px = costs.fill(base, "buy" if d > 0 else "sell")
                qty = costs.size(equity, fill_px, fill_px - A.price_adj[t])
                if qty > 0:
                    pos = {"k": k, "e": t, "d": d, "stop": stop, "qty": qty, "fill": fill_px}
        # b) the open position during / at the close of bar t
        if pos is not None:
            d, stop = pos["d"], pos["stop"]
            if (A.l[t] <= stop) if d > 0 else (A.h[t] >= stop):
                close(t, STOP_EXIT, min(A.o[t], stop) if d > 0 else max(A.o[t], stop))
            elif data.last_rth[t]:
                close(t, FORCED if t == N - 1 else EOD_EXIT, A.c[t])
                if t == N - 1:
                    break
            elif _exit_hit(p, d, A.c[t], mid[t], up[t], lo[t]):
                pending_exit = True
        if not A.is_rth[t]:
            continue
        # c) this day-session bar's band state and the setup's event at its close
        c = A.c[t]
        above = math.isfinite(up[t]) and c > up[t]
        below = math.isfinite(lo[t]) and c < lo[t]
        r += 1
        if p.trigger == "reentry":
            side = 1 if (prev[1] and math.isfinite(lo[t]) and c >= lo[t]) else \
                (-1 if (prev[0] and math.isfinite(up[t]) and c <= up[t]) else 0)
        elif p.trigger == "pullback":
            m = mid[t]
            tch = {1: math.isfinite(m) and A.l[t] <= m and c > m, -1: math.isfinite(m) and A.h[t] >= m and c < m}
            side = 0
            for s_ in (1, -1):
                if tch[s_] and last_out[s_] is not None and r - last_out[s_] <= p.length and not touched[s_]:
                    side = s_
            for s_ in (1, -1):
                if tch[s_]:
                    touched[s_] = True
            if above:
                last_out[1], touched[1] = r, False
            if below:
                last_out[-1], touched[-1] = r, False
        else:
            side = _side_of(p, above, below, prev, prev2)
        prev2, prev = prev, (above, below)
        # d) entry decision (flat, nothing pending, the account free since the last exit)
        if (side != 0 and pos is None and pending_entry is None and not pending_exit and t >= last_exit
                and (okL[t] if side > 0 else okS[t]) and data.fill_ok[t] and t + 1 < N and win[t + 1]):
            pending_entry = (t, side)
    return out


def check_sim_integrity(sim: SimResult, data: BBData, exec_config: ExecutionConfig, cfg) -> list[str]:
    issues: set[str] = set()
    p = as_params(cfg)
    A = data.A
    mid, up, lo = bands(data, p)
    okL, okS = filter_ok(data, p)
    win = data.window(p.last_entry)
    atr = atr_stop(data)
    if not sim.stressed:
        ref = reference_trades(data, p, exec_config, exec_config.starting_equity)
        got = list(zip(sim.signal_idx.tolist(), sim.entry_ah.tolist(), sim.exit_ah.tolist(), sim.side.tolist(),
                       sim.exit_reason.tolist(), sim.quantity.tolist()))
        if len(ref) != len(got) or any(a[:5] != b[:5] or abs(a[5] - b[5]) > 1e-6 for a, b in zip(ref, got)):
            issues.add("trades_differ_from_reference")
    rth_pos = data.pos_of
    for t in range(len(sim.entry_idx)):
        k, e, x, d, why = int(sim.signal_idx[t]), int(sim.entry_ah[t]), int(sim.exit_ah[t]), int(sim.side[t]), \
            sim.exit_reason[t]
        # the decision bar shows the setup's event on the setup's side
        if not A.is_rth[k]:
            issues.add("entry_without_signal")
        else:
            r = int(rth_pos[k])
            c = A.c[k]
            prev_k = data.rth_ah[r - 1] if r >= 1 else None
            outside = (lambda j, s: (A.c[j] < lo[j]) if s < 0 else (A.c[j] > up[j]))
            # "outside" on the side the setup reads: fades read the opposite band of the trade's side
            band_side = -d if p.mode == "fade" else d
            if p.trigger == "reentry":
                back = (c >= lo[k]) if d > 0 else (c <= up[k])
                ok_ev = prev_k is not None and bool(outside(prev_k, band_side)) and bool(back)
            elif p.trigger == "pullback":
                tch = (lambda j: (A.l[j] <= mid[j]) and (A.c[j] > mid[j])) if d > 0 else \
                    (lambda j: (A.h[j] >= mid[j]) and (A.c[j] < mid[j]))
                ok_ev = bool(tch(k))
                found = False
                for back_n in range(1, p.length + 1):          # walk back to the last close outside
                    if r - back_n < 0:
                        break
                    j = data.rth_ah[r - back_n]
                    if bool(outside(j, band_side)):
                        found = True
                        break
                    if bool(tch(j)):
                        break                                    # an earlier touch since the walk
                ok_ev = ok_ev and found
            else:
                now = bool(outside(k, band_side))
                p1 = prev_k is not None and bool(outside(prev_k, band_side))
                if p.trigger == "close":
                    ok_ev = now and not p1
                else:
                    prev2_k = data.rth_ah[r - 2] if r >= 2 else None
                    p2 = prev2_k is not None and bool(outside(prev2_k, band_side))
                    ok_ev = now and p1 and not p2
            if not ok_ev:
                issues.add("entry_without_signal")
        if not (okL[k] if d > 0 else okS[k]):
            issues.add("entry_without_filter")
        if not sim.stressed:
            if e != k + 1:
                issues.add("entry_fill_not_next_open")
            if not win[e]:
                issues.add("entry_outside_window")
        if abs(sim.entry_base[t] - A.o[e]) > _EPS or d * (sim.entry_px[t] - sim.entry_base[t]) < -_EPS:
            issues.add("entry_fill_not_next_open")
        stop = sim.entry_base[t] - d * p.stop_atr * atr[k]
        if abs(sim.stop_level[t] - stop) > 1e-9 * max(1.0, abs(stop)):
            issues.add("stop_not_per_rule")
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
        elif why == SIGNAL_EXIT:
            j = x - 1
            if j < e or not _exit_hit(p, d, A.c[j], mid[j], up[j], lo[j]):
                issues.add("signal_exit_without_signal")
            if any(hit(i) for i in range(e, x)):
                issues.add("stop_exit_without_touch")
            if d * (A.o[x] - sim.exit_px[t]) < -_EPS:
                issues.add("signal_exit_not_next_open")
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


def _cut_data(bars: pl.DataFrame, frac: float | None) -> BBData:
    key = (id(bars), bars.height, frac)
    if key not in _CUTS:
        b = bars.sort("bar_open_ts")
        _CUTS[key] = BBData(b if frac is None else b.head(int(b.height * frac)))
    return _CUTS[key]


def truncation_invariance(
    bars: pl.DataFrame, cfg, *, exec_config: ExecutionConfig,
    cut_fracs: tuple[float, ...] = (0.35, 0.6, 0.85),
) -> list[str]:
    """Return a list of mismatch descriptions (empty = no look-ahead detected)."""
    eq0 = exec_config.starting_equity
    full = simulate_bb(_cut_data(bars, None), cfg, exec_config=exec_config, starting_equity=eq0)
    problems: list[str] = []
    for frac in cut_fracs:
        part = simulate_bb(_cut_data(bars, frac), cfg, exec_config=exec_config, starting_equity=eq0)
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
