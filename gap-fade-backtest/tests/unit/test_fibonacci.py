"""Deterministic checks for the Fibonacci pullback family: the grid, the leg tables against literal loops,
the simulator against the bar-by-bar reference loop (both sides, every anchor / trigger / stop / target),
hand-worked fills, the integrity checks catching tampering, causality, and the stage-4 local moves."""

from __future__ import annotations

from dataclasses import replace
from datetime import date, timedelta

import numpy as np
import pytest
import yaml

from src.experiments import fb_integrity
from src.experiments.fb_grid import fb_grid_v1
from src.experiments.funnel_config import LocalPerturbationCfg
from src.experiments.funnel_robustness import local_perturbations_fb
from src.strategies.fibonacci import backtest as bt
from src.strategies.fibonacci.backtest import FBData, FBParams, aggregate_all_hours, simulate_fb
from src.strategies.fibonacci.config import FibonacciV1Config
from src.strategies.linreg_trendlines import pine
from src.utils.config_models import ExecutionConfig

EC = ExecutionConfig(**yaml.safe_load(open("configs/execution/futures.yaml")))
EQ0 = EC.starting_equity
DAYS = tuple(d for d in (date(2024, 3, 4) + timedelta(days=i) for i in range(60)) if d.weekday() < 5)


def synthetic_1m(days, seed=0):
    """CME-like all-hours 1-minute bars (18:00 previous day to 17:00, RTH 09:30-16:00), a driftless
    random walk on the 0.25 tick grid (tests/unit/test_trendline_hedge.py's helper floors its steps,
    which makes it trend down, so pullbacks barely happen)."""
    import polars as pl
    from datetime import datetime
    rng = np.random.default_rng(seed)
    rows, px = [], 18000.0
    for d in days:
        t = datetime(d.year, d.month, d.day, 18, 0) - timedelta(days=1)
        end = datetime(d.year, d.month, d.day, 17, 0)
        while t < end:
            c = px + round(float(rng.normal(0, 2)) / 0.25) * 0.25
            mins = t.hour * 60 + t.minute
            rows.append({"ny": t, "open": px, "high": max(px, c) + 0.5, "low": min(px, c) - 0.5, "close": c,
                         "volume": 100, "is_regular_session": 570 <= mins < 960, "session_date_ny": d})
            px = c
            t += timedelta(minutes=1)
    df = pl.DataFrame(rows).with_columns(pl.col("ny").dt.replace_time_zone("America/New_York").alias("_ny"))
    return df.with_columns(pl.col("_ny").dt.convert_time_zone("UTC").alias("bar_open_ts"),
                           pl.lit(0.0).alias("price_adjustment")).drop("ny", "_ny")


@pytest.fixture(scope="module")
def bars():
    return synthetic_1m(DAYS, seed=7)


@pytest.fixture(scope="module")
def data5(bars):
    return FBData(aggregate_all_hours(bars, 5))


def cfg(**kw) -> FibonacciV1Config:
    return FibonacciV1Config(symbol="NQ", **kw)


def test_grid_size_and_unique_ids():
    g = fb_grid_v1(("NQ",))
    assert len(g) == 5184
    assert len({ce.config_id for ce in g}) == 5184


def _literal_pivot_legs(h, l, atr, n, min_leg):
    """The leg rule written out bar by bar, from the definition in pivot_legs' docstring."""
    N = len(h)
    rows = []
    last_hi = last_lo = -1
    for t in range(N):
        b = t - n
        if b - n < 0:
            continue
        is_hi = all(h[b - k] < h[b] for k in range(1, n + 1)) and all(h[b + k] <= h[b] for k in range(1, n + 1))
        is_lo = all(l[b - k] > l[b] for k in range(1, n + 1)) and all(l[b + k] >= l[b] for k in range(1, n + 1))
        if is_hi:
            last_hi = b
            o = last_lo
            if 0 <= o < b and min(l[o:t + 1]) >= l[o]:
                H = max(h[o:t + 1])
                hb = o + list(h[o:t + 1]).index(H)
                if np.isfinite(atr[t]) and H - l[o] >= min_leg * atr[t] and H > l[o]:
                    rows.append((1, t, H, l[o], min(l[hb:t + 1])))
        if is_lo:
            last_lo = b
            o = last_hi
            if 0 <= o < b and max(h[o:t + 1]) <= h[o]:
                L = min(l[o:t + 1])
                lb = o + list(l[o:t + 1]).index(L)
                if np.isfinite(atr[t]) and h[o] - L >= min_leg * atr[t] and h[o] > L:
                    rows.append((-1, t, L, h[o], max(h[lb:t + 1])))
    rows = [r for i, r in enumerate(rows) if i == len(rows) - 1 or rows[i + 1][1] != r[1]]
    return rows


@pytest.mark.parametrize("n", [3, 5, 10])
def test_pivot_legs_match_literal_loop(data5, n):
    A = data5.A
    atr = pine.atr(A.h, A.l, A.c, 14)
    lg = bt.pivot_legs(A.h, A.l, atr, n, 2.0)
    ref = _literal_pivot_legs(A.h, A.l, atr, n, 2.0)
    got = list(zip(lg.d.tolist(), lg.conf.tolist(), lg.ext.tolist(), lg.org.tolist(), lg.pre.tolist()))
    assert len(got) == len(ref) > 10
    assert got == ref
    assert (lg.end[:-1] == lg.conf[1:]).all()


def test_session_legs_are_the_overnight_and_prior_ranges(data5):
    A = data5.A
    atr = pine.atr(A.h, A.l, A.c, 14)
    on = bt.session_legs(data5, "overnight", atr, 0.0)
    pr = bt.session_legs(data5, "prior_rth", atr, 0.0)
    starts = data5.rth_ah[data5.day_start_idx]
    for i in range(len(on.d)):
        s0 = int(on.conf[i]) + 1
        assert s0 in starts and A.is_rth[s0] and not A.is_rth[s0 - 1]
        idx = np.flatnonzero((A.session == A.session[s0]) & (np.arange(A.n) < s0))
        H, L = A.h[idx].max(), A.l[idx].min()
        assert {on.ext[i], on.org[i]} == {H, L}
        assert on.d[i] == (1 if np.argmax(A.h[idx]) > np.argmin(A.l[idx]) else -1)
        assert A.session[on.end[i]] == A.session[s0] and data5.last_rth[on.end[i]]
    assert len(on.d) >= len(DAYS) - 1 and len(pr.d) > 0
    for i in range(len(pr.d)):          # the previous day session's range, not yet extended overnight
        s0 = int(pr.conf[i]) + 1
        prev = np.flatnonzero(A.is_rth & (A.session < A.session[s0]))
        idx = prev[A.session[prev] == A.session[prev[-1]]]
        H, L = A.h[idx].max(), A.l[idx].min()
        assert {pr.ext[i], pr.org[i]} == {H, L}
        gap = np.arange(idx[-1] + 1, s0)
        if pr.d[i] > 0:
            assert A.h[gap].max() <= H
        else:
            assert A.l[gap].min() >= L


@pytest.mark.parametrize("anchor", ["pivot5", "pivot10", "overnight", "prior_rth"])
@pytest.mark.parametrize("trigger", ["limit", "close"])
def test_simulator_matches_reference_on_every_stop_and_target(data5, anchor, trigger):
    n_trades = 0
    for level in (0.382, 0.618, 0.786):
        for trend in ("none", "ema200", "vwap"):
            for stop in ("origin", "leg0.25", "atr1.5"):
                for target in ("swing", "ext1.272", "r2"):
                    c = cfg(anchor=anchor, level=level, trigger=trigger, trend=trend, stop=stop, target=target)
                    sim = simulate_fb(data5, c, exec_config=EC, starting_equity=EQ0)
                    assert fb_integrity.check_sim_integrity(sim, data5, EC, c) == []
                    n_trades += len(sim.entry_idx)
    # A driftless 1-minute walk almost always retraces or breaks the prior day's range overnight, so the
    # prior_rth legs rarely survive to the open here (on NQ 2018-2022 they trade ~20 times a year).
    assert n_trades > 0 or anchor == "prior_rth"


def test_both_sides_and_all_exit_kinds_occur(data5):
    sides, reasons = set(), set()
    for anchor in ("pivot5", "pivot10"):
        for target in ("swing", "r2"):
            sim = simulate_fb(data5, cfg(anchor=anchor, level=0.5, target=target), exec_config=EC, starting_equity=EQ0)
            sides |= set(sim.side.tolist())
            reasons |= set(sim.exit_reason.tolist())
    assert sides == {1, -1}
    assert {"stop_exit", "target_exit"} <= reasons


def test_limit_fill_rules(data5):
    A = data5.A
    c = cfg(anchor="pivot5", level=0.618, trigger="limit")
    sim = simulate_fb(data5, c, exec_config=EC, starting_equity=EQ0)
    assert len(sim.entry_idx)
    for t in range(len(sim.entry_idx)):
        e, d, P = int(sim.entry_ah[t]), int(sim.side[t]), sim.entry_level[t]
        assert sim.signal_idx[t] == e - 1
        if d > 0:
            assert A.l[e] <= P - 0.25 and sim.entry_base[t] == min(A.o[e], P)
        else:
            assert A.h[e] >= P + 0.25 and sim.entry_base[t] == max(A.o[e], P)
        assert d * (sim.entry_px[t] - sim.entry_base[t]) == pytest.approx(0.25)     # 1 tick of slippage
        if sim.exit_reason[t] == "target_exit":
            assert sim.exit_ah[t] > e                                                 # never on the fill bar


def test_close_trigger_fills_next_open(data5):
    A = data5.A
    sim = simulate_fb(data5, cfg(anchor="pivot5", level=0.5, trigger="close"), exec_config=EC, starting_equity=EQ0)
    assert len(sim.entry_idx)
    for t in range(len(sim.entry_idx)):
        k, e, d, P = int(sim.signal_idx[t]), int(sim.entry_ah[t]), int(sim.side[t]), sim.entry_level[t]
        assert e == k + 1 and sim.entry_base[t] == A.o[e]
        assert (A.l[k] <= P < A.c[k]) if d > 0 else (A.c[k] < P <= A.h[k])


def test_integrity_catches_tampering(data5):
    c = cfg(anchor="pivot5", level=0.5)
    sim = simulate_fb(data5, c, exec_config=EC, starting_equity=EQ0)
    assert len(sim.entry_idx) > 2
    bad = replace(sim, exit_px=sim.exit_px + sim.side * 5.0)
    bad.target_level, bad.entry_level = sim.target_level, sim.entry_level
    assert set(fb_integrity.check_sim_integrity(bad, data5, EC, c)) & {
        "stop_fill_better_than_rule", "target_fill_better_than_rule"}
    bad = replace(sim, entry_base=sim.entry_base - sim.side * 3.0)
    bad.target_level, bad.entry_level = sim.target_level, sim.entry_level
    assert "entry_fill_better_than_rule" in fb_integrity.check_sim_integrity(bad, data5, EC, c)
    bad = replace(sim, signal_idx=sim.signal_idx[::-1].copy())
    bad.target_level, bad.entry_level = sim.target_level, sim.entry_level
    assert "trades_differ_from_reference" in fb_integrity.check_sim_integrity(bad, data5, EC, c)


@pytest.mark.parametrize("anchor", ["pivot5", "overnight", "prior_rth"])
def test_truncation_invariance(bars, anchor):
    b5 = aggregate_all_hours(bars, 5)
    for trigger in ("limit", "close"):
        c = cfg(anchor=anchor, level=0.5, trigger=trigger)
        assert fb_integrity.truncation_invariance(b5, c, exec_config=EC, cut_fracs=(0.3, 0.55, 0.8)) == []


def test_stress_knobs_run(data5):
    c = cfg(anchor="pivot5", level=0.5)
    base = simulate_fb(data5, c, exec_config=EC, starting_equity=EQ0)
    late = simulate_fb(data5, c, exec_config=EC, starting_equity=EQ0, entry_delay_bars=1)
    miss = simulate_fb(data5, c, exec_config=EC, starting_equity=EQ0, missed_entry_frac=0.5, stress_seed=3)
    assert late.stressed and miss.stressed
    assert len(miss.entry_idx) < len(base.entry_idx)
    assert (late.entry_base == data5.A.o[late.entry_ah]).all()


def test_local_moves():
    lc = LocalPerturbationCfg(int_rel=0.2, stop_atr_abs=0.5, fib_level_abs=0.03, stop_leg_abs=0.1,
                              target_ext_abs=0.1, target_r_abs=0.5)
    p = FBParams.from_config(cfg(anchor="pivot10", level=0.618, stop="leg0.25", target="ext1.618"))
    moves = dict(local_perturbations_fb(p, lc))
    assert set(moves) == {"level=0.588", "level=0.648", "pivot_len=8", "pivot_len=12", "stop_leg=0.15",
                          "stop_leg=0.35", "target_ext=0.518", "target_ext=0.718"}
    p = FBParams.from_config(cfg(anchor="overnight", level=0.382, stop="origin", target="swing"))
    assert [k for k, _ in local_perturbations_fb(p, lc)] == ["level=0.352", "level=0.412"]
