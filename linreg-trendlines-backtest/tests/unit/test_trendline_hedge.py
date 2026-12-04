"""Deterministic checks for the Trendline Hedge family: the grid, fills and timing, windows, priority,
the session close, stops, the integrity checks (clean runs and tampered trades), causality, and the
Pine ports (hand-worked examples)."""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
from datetime import date, datetime, timedelta

import numpy as np
import polars as pl
import pytest
import yaml

from src.experiments import th_integrity
from src.experiments.funnel_config import LocalPerturbationCfg
from src.experiments.funnel_robustness import local_perturbations_th
from src.experiments.th_grid import th_grid_v1
from src.strategies.trendline_hedge import backtest as bt
from src.strategies.trendline_hedge import indicators as ind
from src.strategies.trendline_hedge import pine
from src.strategies.trendline_hedge.backtest import (
    Signals, THData, THParams, aggregate_all_hours, align_htf, simulate_th,
)
from src.strategies.trendline_hedge.config import TrendlineHedgeV1Config
from src.utils.config_models import ExecutionConfig

NY = "America/New_York"
EC = ExecutionConfig(**yaml.safe_load(open("configs/execution/futures.yaml")))
EQ0 = EC.starting_equity
TICK = 0.25


def synthetic_1m(days=(date(2024, 3, 12), date(2024, 3, 13)), seed=0, flat=False) -> pl.DataFrame:
    """CME-like all-hours 1-minute bars: 18:00 previous day to 17:00, RTH 09:30-16:00."""
    rng = np.random.default_rng(seed)
    rows = []
    px = 18000.0
    for d in days:
        t = datetime(d.year, d.month, d.day, 18, 0) - timedelta(days=1)
        end = datetime(d.year, d.month, d.day, 17, 0)
        while t < end:
            step = 0.0 if flat else float(rng.normal(0, 2)) // 0.25 * 0.25
            o = px
            c = px + step
            hi, lo = max(o, c) + 0.5, min(o, c) - 0.5
            mins = t.hour * 60 + t.minute
            rows.append({"ny": t, "open": o, "high": hi, "low": lo, "close": c, "volume": 100,
                         "is_regular_session": 570 <= mins < 960, "session_date_ny": d})
            px = c
            t += timedelta(minutes=1)
    df = pl.DataFrame(rows).with_columns(pl.col("ny").dt.replace_time_zone(NY).alias("bar_open_ts_ny"))
    return df.with_columns(pl.col("bar_open_ts_ny").dt.convert_time_zone("UTC").alias("bar_open_ts"),
                           pl.lit(0.0).alias("price_adjustment")).drop("ny")



D = date(2024, 3, 12)


@pytest.fixture(scope="module")
def data():
    return THData(aggregate_all_hours(synthetic_1m(), 5))


def ah(data: THData, d: date, hh: int, mm: int) -> int:
    """All-hours index of the 5m bar opening at d hh:mm NY."""
    target = np.datetime64(datetime(d.year, d.month, d.day, hh, mm))
    ny = data._df["bar_open_ts"].dt.convert_time_zone(NY).dt.replace_time_zone(None).to_numpy()
    return int(np.flatnonzero(ny == target)[0])


def P(**kw) -> THParams:
    return THParams.from_config(TrendlineHedgeV1Config(symbol="NQ", **kw))


def blank(data: THData) -> Signals:
    z = np.zeros(data.A.n, bool)
    return Signals(dn_long=z.copy(), tw_long=z.copy(), tw_short=z.copy(), tw_exit_long=z.copy(),
                   tw_exit_short=z.copy(), dn_exit=z.copy(), atr=np.full(data.A.n, 4.0))


@pytest.fixture
def inject(monkeypatch):
    """Replace the signal builder (simulator and integrity checks) with fixed arrays."""
    def _set(sig):
        monkeypatch.setattr(bt, "signals", lambda data, p: sig)
        monkeypatch.setattr(th_integrity, "signals", lambda data, p: sig)
    return _set


def run(data, p, **kw):
    return simulate_th(data, p, exec_config=EC, starting_equity=EQ0, **kw)


# ---------------------------------------------------------------------------- grid

def test_grid_size_and_collapse():
    g = th_grid_v1(("NQ",))
    assert len(g) == 2880
    assert Counter(c.config.legs for c in g) == {"both": 2592, "twoway": 216, "donchian": 72}
    # a setup that does not trade has its settings pinned
    a = TrendlineHedgeV1Config(symbol="NQ", legs="donchian", ce_mult=2.0, tw_cutoff=60)
    assert a == TrendlineHedgeV1Config(symbol="NQ", legs="donchian")
    b = TrendlineHedgeV1Config(symbol="NQ", legs="twoway", dn_length=80, dn_exit="mid")
    assert b == TrendlineHedgeV1Config(symbol="NQ", legs="twoway")


def test_local_moves_only_touch_traded_setups():
    lc = LocalPerturbationCfg(int_rel=0.2, stop_atr_abs=0.5, ce_mult_abs=0.5, cutoff_abs=30, pivot_abs=1, slope_rel=0.33)
    names = lambda p: {m.split("=")[0] for m, _ in local_perturbations_th(p, lc)}
    assert names(P(legs="donchian")) == {"dn_length", "dn_slope"}
    assert names(P(legs="twoway", stop="1.5")) == {"ce_mult", "tw_cutoff", "sat_pivot", "stop_atr"}
    moves = dict(local_perturbations_th(P(), lc))
    assert moves["dn_length=48"].dn_length == 48 and moves["dn_length=72"].dn_length == 72
    assert moves["tw_cutoff=90"].tw_cutoff == 90 and moves["sat_pivot=6"].sat_pivot == 6


# ---------------------------------------------------------------------------- timing and fills

def test_next_bar_fill_and_exit(data, inject):
    s = blank(data)
    k, x = ah(data, D, 10, 0), ah(data, D, 10, 30)
    s.dn_long[k] = True
    s.dn_exit[x] = True
    inject(s)
    sim = run(data, P())
    A = data.A
    assert sim.signal_idx[0] == k and sim.entry_ah[0] == k + 1 and sim.exit_ah[0] == x + 1
    assert sim.entry_px[0] == A.o[k + 1] + TICK and sim.exit_px[0] == A.o[x + 1] - TICK
    qty = sim.quantity[0]
    assert qty == 2 * 20                                            # 2 NQ contracts at ~18,000 with $1M
    assert sim.realized_pnl[0] == pytest.approx((sim.exit_px[0] - sim.entry_px[0]) * qty - 2 * 2 * 2.50)
    assert sim.exit_reason[0] == "signal_exit"
    assert data.ts[sim.entry_idx[0]] == data._df["bar_open_ts"][int(k + 1)]   # day-session index maps back
    assert th_integrity.check_sim_integrity(sim, data, EC, P()) == []


def test_premarket_decision_fills_at_the_open(data, inject):
    s = blank(data)
    k = ah(data, D, 9, 25)
    s.tw_long[k] = True
    inject(s)
    sim = run(data, P())
    assert sim.entry_ah[0] == ah(data, D, 9, 30)
    assert th_integrity.check_sim_integrity(sim, data, EC, P()) == []


def test_windows_are_minutes_from_open_and_to_close(data):
    assert data.from_open[ah(data, D, 9, 30)] == 0 and data.from_open[ah(data, D, 11, 25)] == 115
    assert data.to_close[ah(data, D, 15, 25)] == 35 and data.to_close[ah(data, D, 15, 30)] == 30
    assert not data.fill_ok[ah(data, D, 15, 55)] and data.fill_ok[ah(data, D, 9, 25)]
    assert not data.fill_ok[ah(data, D, 9, 20)]
    sig = bt._build_signals(data, P())
    nx = np.flatnonzero(sig.tw_long | sig.tw_short) + 1
    assert ((data.from_open[nx] >= 0) & (data.from_open[nx] < 120)).all()
    nd = np.flatnonzero(sig.dn_long) + 1
    assert ((data.from_open[nd] >= 0) & (data.to_close[nd] > 30)).all()


def test_session_close_and_no_overnight(data, inject):
    s = blank(data)
    s.dn_long[ah(data, D, 15, 0)] = True
    inject(s)
    sim = run(data, P())
    last = ah(data, D, 15, 55)
    assert sim.exit_reason[0] == "eod_exit" and sim.exit_ah[0] == last
    assert sim.exit_px[0] == data.A.c[last] - TICK


def test_donchian_wins_same_bar_tie(data, inject):
    s = blank(data)
    k = ah(data, D, 10, 0)
    s.dn_long[k] = s.tw_short[k] = True
    inject(s)
    sim = run(data, P())
    assert sim.setup.tolist() == ["donchian"] and sim.side.tolist() == [1]


def test_exit_bar_blocks_same_bar_entry_but_not_next(data, inject):
    s = blank(data)
    a, x = ah(data, D, 10, 0), ah(data, D, 10, 30)
    s.dn_long[a] = True
    s.dn_exit[x] = True
    s.tw_long[x] = True            # same close as the exit signal: still in a position -> no entry
    s.tw_short[x + 1] = True       # flat at the next close (exit filled at its open) -> taken
    inject(s)
    sim = run(data, P())
    assert sim.setup.tolist() == ["donchian", "twoway"] and sim.signal_idx[1] == x + 1
    assert th_integrity.check_sim_integrity(sim, data, EC, P()) == []


def test_stop_live_from_fill_bar(data, inject):
    s = blank(data)
    s.dn_long[ah(data, D, 10, 0)] = True
    s.atr[:] = 0.01                # stop 0.01 x 1.5 under the open: touched inside the fill bar
    inject(s)
    p = P(stop="1.5")
    sim = run(data, p)
    e = sim.entry_ah[0]
    assert sim.exit_reason[0] == "stop_exit" and sim.exit_ah[0] == e
    stop = data.A.o[e] - 1.5 * 0.01
    assert sim.stop_level[0] == pytest.approx(stop)
    assert sim.exit_px[0] == pytest.approx(min(data.A.o[e], stop) - TICK)
    assert th_integrity.check_sim_integrity(sim, data, EC, p) == []


def test_random_signals_match_reference_loop(data, inject):
    rng = np.random.default_rng(7)
    for trial in range(20):
        s = blank(data)
        nx = np.minimum(np.arange(data.A.n) + 1, data.A.n - 1)
        tw_win = data.fill_ok & (data.from_open[nx] >= 0) & (data.from_open[nx] < 120)
        dn_win = data.fill_ok & (data.from_open[nx] >= 0) & (data.to_close[nx] > 30)
        for f, w in (("dn_long", dn_win), ("tw_long", tw_win), ("tw_short", tw_win)):
            getattr(s, f)[:] = (rng.random(data.A.n) < 0.05) & w
        s.tw_short &= ~s.tw_long
        for f in ("tw_exit_long", "tw_exit_short", "dn_exit"):
            getattr(s, f)[:] = rng.random(data.A.n) < 0.05
        s.atr[:] = rng.uniform(0.5, 6.0, data.A.n)
        inject(s)
        p = P(stop=["none", "1.5", "2.5"][trial % 3])
        sim = run(data, p)
        assert len(sim.entry_ah) >= 2
        assert th_integrity.check_sim_integrity(sim, data, EC, p) == []


def test_integrity_catches_tampering(data, inject):
    s = blank(data)
    k, x = ah(data, D, 10, 0), ah(data, D, 10, 30)
    s.dn_long[k] = True
    s.dn_exit[x] = True
    inject(s)
    p = P()
    clean = run(data, p)
    late = replace(clean, exit_ah=clean.exit_ah + 1, exit_idx=clean.exit_idx + 1)
    assert "signal_exit_not_per_rule" in th_integrity.check_sim_integrity(late, data, EC, p)
    better = replace(clean, entry_px=clean.entry_px - 1.0)
    assert "entry_fill_better_than_market" in th_integrity.check_sim_integrity(better, data, EC, p)
    early = replace(clean, entry_ah=clean.entry_ah - 1, entry_idx=clean.entry_idx - 1)
    issues = th_integrity.check_sim_integrity(early, data, EC, p)
    assert "trades_differ_from_reference" in issues and "entry_not_next_bar" in issues
    flipped = replace(clean, side=-clean.side)
    assert "entry_without_signal" in th_integrity.check_sim_integrity(flipped, data, EC, p)
    dropped = replace(clean, **{f: getattr(clean, f)[:0] for f in (
        "signal_idx", "entry_idx", "exit_idx", "quantity", "entry_px", "exit_px", "entry_commission",
        "realized_pnl", "forced_close", "exit_reason", "stop_level", "entry_base", "side", "setup",
        "entry_ah", "exit_ah")})
    assert "trades_differ_from_reference" in th_integrity.check_sim_integrity(dropped, data, EC, p)


def test_real_signals_clean_and_truncation_invariant():
    days = tuple(date(2024, 3, 4) + timedelta(days=i) for i in range(12) if (date(2024, 3, 4) + timedelta(days=i)).weekday() < 5)
    bars = aggregate_all_hours(synthetic_1m(days=days, seed=5), 5)
    d = THData(bars)
    for legs in ("both", "twoway", "donchian"):
        p = replace(P(legs=legs, rsi_filter="off", stop="1.5"), dn_length=20, sat_pivot=3, dn_ema_long=50)
        sim = simulate_th(d, p, exec_config=EC, starting_equity=EQ0)
        assert th_integrity.check_sim_integrity(sim, d, EC, p) == []
        assert th_integrity.truncation_invariance(bars, p, exec_config=EC) == []


def test_htf_alignment_uses_closed_bars_only(data):
    H = data.htf(15)
    vals = np.arange(H.n, dtype=float)
    a = align_htf(data.A.avail, H.avail, vals)
    h_1000 = int(np.flatnonzero(H.ts == data.A.ts[ah(data, D, 10, 0)])[0])    # 15m bar 10:00-10:15
    assert a[ah(data, D, 10, 10)] == h_1000          # 5m 10:10-10:15 closes with it
    assert a[ah(data, D, 10, 5)] == h_1000 - 1       # 10:05-10:10: only 09:45-10:00 has closed
    H60 = data.htf(60)
    assert (H60.tod % 60 == 0).all()


# ---------------------------------------------------------------------------- Pine ports

def test_ema_and_rma_seeding():
    x = np.arange(1, 11, dtype=float)
    e = pine.ema(x, 3)
    assert np.isnan(e[1]) and e[2] == 2.0 and e[3] == pytest.approx(0.5 * 4 + 0.5 * 2)
    r = pine.rma(x, 3)
    assert r[2] == 2.0 and r[3] == pytest.approx(2 + (4 - 2) / 3)


def test_pivot_tie_rule():
    x = np.array([1, 2, 3, 5, 5, 3, 2, 1, 0], float)
    left = pine.pivots(x, 2, 2, high=True, tie="left_strict")
    strict = pine.pivots(x, 2, 2, high=True, tie="strict")
    assert np.flatnonzero(~np.isnan(left)).tolist() == [5]       # pivot bar 3 (first 5), known at 5
    assert np.isnan(strict).all()


def test_chandelier_matches_pine_recursion():
    rng = np.random.default_rng(1)
    c = 100 + np.cumsum(rng.normal(0, 1, 400))
    h, l = c + 0.5, c - 0.5
    ce = ind.chandelier(h, l, c, atr_len=5, lookback=5, mult=2.0)
    a = 2.0 * pine.atr(h, l, c, 5)
    ls_raw = pine.highest(c, 5) - a
    for t in range(10, 400):
        prev = ce["long_stop"][t - 1]
        exp = max(ls_raw[t], prev) if c[t - 1] > prev else ls_raw[t]
        assert ce["long_stop"][t] == pytest.approx(exp)
        d_exp = 1 if c[t] > ce["short_stop"][t - 1] else -1 if c[t] < ce["long_stop"][t - 1] else ce["dir"][t - 1]
        assert ce["dir"][t] == d_exp
    assert (ce["sell"] == ((ce["dir"] == -1) & (np.roll(ce["dir"], 1) == 1))).all()


def test_donchian_trendline_hand_example():
    # 60-bar channel replaced by 3 for a hand-checkable case
    h = np.array([10, 11, 12, 13, 12.5, 12, 11.5, 11, 10.5, 10.6, 13.5, 14], float)
    l = h - 1
    c = h - 0.5
    d = ind.donchian_trendline(h, l, c, length=3, atr_len=2, slope_mult=0.03)
    # bar 3 makes a new 3-bar high; bar 4 high < top[3] -> line starts at high[3] = 13 on bar 4
    assert d["upper_line"][4] == 13.0
    a = pine.atr(h, l, c, 2)
    step = (2 * a[2]) * 0.03            # atrLongHeight frozen at the breakout bar's previous bar
    assert d["upper_line"][5] == pytest.approx(13.0 - step)
    # close crosses above the falling line on bar 10
    assert d["long_entry"][10] and not d["long_entry"][9]


def test_sat_simple_breakout():
    """Two falling pivot highs then price breaks the line: one 'crossed & closed' alert."""
    k = 2
    h = np.array([5, 6, 10, 6, 5, 4, 5, 8, 5, 4, 3, 3.5, 4, 4.2, 9, 9, 9], float)
    l, o = h - 1, h - 0.5
    c = h - 0.2
    p = ind.SATParams(pivot_strength=k, candles_for_cross=3)
    # pivots: bar 2 (10) and bar 7 (8): structure needs a previous pivot -> prepend one
    h = np.concatenate([[1, 2, 11, 2, 1], h])
    l, o, c = h - 1, h - 0.5, h - 0.2
    res = ind.sat_alerts(o, h, l, c, np.ones(len(h), bool), p)
    fired = np.flatnonzero(res["res_cross_close"]).tolist()
    assert fired == [19]




def test_grid_v2_size_and_fixed_values():
    from src.experiments.th_grid import th_grid_v2

    g = th_grid_v2(("NQ",))
    assert len(g) == 960
    assert len({ce.config_id for ce in g}) == 960
    c = g[0].config
    assert (c.timeframe, c.legs, c.tw_direction, c.rsi_filter, c.dn_trend, c.dn_exit) == \
        ("5min", "both", "both", "tl", "on", "mid")
    assert {ce.config.sat_pivot for ce in g} == {3, 5, 10}
    from src.strategies.trendline_hedge.backtest import THParams
    p = THParams.from_config(next(ce.config for ce in g if ce.config.sat_pivot == 10 and ce.config.stop == "0.75"))
    assert p.sat_pivot == 10 and p.stop_atr == 0.75
