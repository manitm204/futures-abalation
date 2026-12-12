"""Deterministic checks for the Bollinger Band family: the grid, the bands against literal loops (population
SD, the width-matched control bands), the setups' events against literal definitions, the simulator against
the bar-by-bar reference loop (both modes, every trigger / band / filter / exit / stop), hand-worked fills,
the integrity checks catching tampering, causality, and the stage-4 local moves. Synthetic data only."""

from __future__ import annotations

from dataclasses import replace
from datetime import date, timedelta

import numpy as np
import pytest
import yaml

from src.experiments import bb_integrity
from src.experiments.bb_grid import bb_grid_v1
from src.experiments.funnel_config import LocalPerturbationCfg
from src.experiments.funnel_robustness import local_perturbations_bb
from src.strategies.bollinger import backtest as bt
from src.strategies.bollinger.backtest import BBData, BBParams, aggregate_all_hours, simulate_bb
from src.strategies.bollinger.config import BollingerV1Config
from src.strategies.linreg_trendlines import pine
from src.utils.config_models import ExecutionConfig
from tests.unit.test_fibonacci import synthetic_1m

EC = ExecutionConfig(**yaml.safe_load(open("configs/execution/futures.yaml")))
EQ0 = EC.starting_equity
DAYS = tuple(d for d in (date(2024, 3, 4) + timedelta(days=i) for i in range(70)) if d.weekday() < 5)


@pytest.fixture(scope="module")
def bars():
    return synthetic_1m(DAYS, seed=11)


@pytest.fixture(scope="module")
def data15(bars):
    return BBData(aggregate_all_hours(bars, 15))


@pytest.fixture(scope="module")
def data30(bars):
    return BBData(aggregate_all_hours(bars, 30))


def P(**kw) -> BBParams:
    base = dict(symbol="NQ", timeframe="15min", mode="fade", trigger="close", length=20, mult=2.0, band="sd",
                filter="none", exit="mid", stop_atr=3.0)
    base.update(kw)
    return BBParams(**base)


def test_grid_size_and_unique_ids():
    g = bb_grid_v1(("ES",))
    assert len(g) == 10368
    assert len({ce.config_id for ce in g}) == 10368
    c = BollingerV1Config(symbol="ES", setup="break_close2", stop="atr1.5")
    p = BBParams.from_config(c)
    assert (p.mode, p.trigger, p.stop_atr, p.setup) == ("break", "close2", 1.5, "break_close2")


def test_bands_match_literal_loops(data15):
    c, h, l = data15.close, data15.high, data15.low
    n = 20
    mid, sd = bt.rolling_mean_sd(c, n)
    for t in (n - 2, n - 1, 300, len(c) - 1):
        if t < n - 1:
            assert np.isnan(mid[t]) and np.isnan(sd[t])
            continue
        w = c[t - n + 1:t + 1]
        m = sum(w) / n
        assert mid[t] == pytest.approx(m, rel=1e-12)
        assert sd[t] == pytest.approx((sum((x - m) ** 2 for x in w) / n) ** 0.5, rel=1e-9)   # ddof = 0
    q = bt.band_parts(data15, n, 100)
    atr_n = pine.atr(h, l, c, n)
    t = 400
    assert q["c_atr"][t] == pytest.approx(np.median(sd[t - 99:t + 1] / atr_n[t - 99:t + 1]), rel=1e-12)
    assert q["c_pct"][t] == pytest.approx(np.median(sd[t - 99:t + 1] / mid[t - 99:t + 1]), rel=1e-12)
    for band, w in (("sd", 2.0 * sd[t]), ("atr", 2.0 * atr_n[t] * q["c_atr"][t]),
                    ("pct", 2.0 * mid[t] * q["c_pct"][t])):
        m_, u_, l_ = bt.bands_rth(data15, P(band=band, cal_bars=100))
        assert u_[t] - m_[t] == pytest.approx(w, rel=1e-12) and m_[t] - l_[t] == pytest.approx(w, rel=1e-12)
    # no bands until every band type's calibration exists; the same span for every band type
    valid = [np.isfinite(bt.bands_rth(data15, P(band=b, cal_bars=100))[1]) for b in ("sd", "atr", "pct")]
    assert (valid[0] == valid[1]).all() and (valid[0] == valid[2]).all()
    assert not valid[0][:100 + n - 2].any()
    # the control bands' median width over the calibration window matches the SD band's (by construction)
    m_, u_, _ = bt.bands_rth(data15, P(band="atr", cal_bars=100))
    ratio = (u_ - m_) / (2.0 * sd)
    assert np.nanmedian(ratio[valid[0]]) == pytest.approx(1.0, abs=0.15)
    # overnight bars carry no bands
    _, up_ah, _ = bt.bands(data15, P(cal_bars=100))
    assert np.isnan(up_ah[~data15.A.is_rth]).all()


@pytest.mark.parametrize("mode,trigger", [("fade", "close"), ("fade", "reentry"), ("break", "close"),
                                          ("break", "close2")])
def test_signals_match_literal_definitions(data15, mode, trigger):
    p = P(mode=mode, trigger=trigger, length=10, mult=1.0, cal_bars=100)
    L, S = bt.signals(data15, p)
    _, up, lo = bt.bands_rth(data15, p)
    c = data15.close
    a = [bool(c[i] > up[i]) for i in range(len(c))]
    b = [bool(c[i] < lo[i]) for i in range(len(c))]
    longs, shorts = [], []
    for i in range(len(c)):
        a1, b1 = (a[i - 1], b[i - 1]) if i >= 1 else (False, False)
        a2, b2 = (a[i - 2], b[i - 2]) if i >= 2 else (False, False)
        if trigger == "close":
            up_ev, dn_ev = a[i] and not a1, b[i] and not b1
        elif trigger == "close2":
            up_ev, dn_ev = a[i] and a1 and not a2, b[i] and b1 and not b2
        else:
            up_ev, dn_ev = a1 and bool(c[i] <= up[i]), b1 and bool(c[i] >= lo[i])
        lg, sh = (dn_ev, up_ev) if mode == "fade" else (up_ev, dn_ev)
        longs.append(lg)
        shorts.append(sh)
    rth = data15.rth_ah
    assert (L[rth] == np.array(longs)).all() and (S[rth] == np.array(shorts)).all()
    assert L[rth].sum() > 5 and S[rth].sum() > 5
    assert not L[~data15.A.is_rth].any() and not S[~data15.A.is_rth].any()


SETUPS = [("fade", "close"), ("fade", "reentry"), ("break", "close"), ("break", "close2"), ("trend", "pullback")]


@pytest.mark.parametrize("mode,trigger", SETUPS)
@pytest.mark.parametrize("band", ["sd", "atr", "pct"])
def test_simulator_matches_reference(data15, mode, trigger, band):
    n_trades = 0
    for flt in ("none", "ema200", "adx"):
        for ex in ("mid", "opposite", "eod"):
            for stop in (1.5, 3.0):
                p = P(mode=mode, trigger=trigger, band=band, filter=flt, exit=ex, stop_atr=stop, length=10,
                      mult=1.5, cal_bars=100, ema_len=50)
                sim = simulate_bb(data15, p, exec_config=EC, starting_equity=EQ0)
                assert bb_integrity.check_sim_integrity(sim, data15, EC, p) == [], (flt, ex, stop)
                n_trades += len(sim.entry_idx)
    assert n_trades > 50


def test_reference_on_30m_bars(data30):
    A = data30.A
    rth_tod = sorted(set(A.tod[A.is_rth].tolist()))
    assert rth_tod[0] == 9 * 60 + 30 and rth_tod[-1] == 15 * 60 + 30    # 30m bars line up with 09:30-16:00
    n = 0
    for mode, trigger in SETUPS:
        for ex in ("mid", "opposite", "eod"):
            p = P(timeframe="30min", mode=mode, trigger=trigger, exit=ex, length=10, mult=1.0, cal_bars=100)
            sim = simulate_bb(data30, p, exec_config=EC, starting_equity=EQ0)
            assert bb_integrity.check_sim_integrity(sim, data30, EC, p) == []
            n += len(sim.entry_idx)
    assert n > 20


def test_both_sides_and_all_exit_kinds_occur(data15):
    sides, reasons = set(), set()
    for mode, trigger in SETUPS:
        for ex in ("mid", "opposite", "eod"):
            p = P(mode=mode, trigger=trigger, exit=ex, length=10, mult=1.0, stop_atr=1.5, cal_bars=100)
            sim = simulate_bb(data15, p, exec_config=EC, starting_equity=EQ0)
            sides |= set(sim.side.tolist())
            reasons |= set(sim.exit_reason.tolist())
    assert sides == {1, -1}
    assert {bt.SIGNAL_EXIT, bt.EOD_EXIT, bt.STOP_EXIT} <= reasons


def test_fills_and_exits_follow_the_rules(data15):
    A = data15.A
    p = P(mode="fade", trigger="close", exit="mid", length=10, mult=1.0, cal_bars=100)
    sim = simulate_bb(data15, p, exec_config=EC, starting_equity=EQ0)
    mid, up, lo = bt.bands(data15, p)
    assert len(sim.entry_idx) > 10
    for t in range(len(sim.entry_idx)):
        k, e, x, d = int(sim.signal_idx[t]), int(sim.entry_ah[t]), int(sim.exit_ah[t]), int(sim.side[t])
        assert e == k + 1 and sim.entry_base[t] == A.o[e]
        # fade long after a close below the lower band, short after a close above the upper band
        assert (A.c[k] < lo[k]) if d > 0 else (A.c[k] > up[k])
        if sim.exit_reason[t] == bt.SIGNAL_EXIT:
            j = x - 1
            assert (A.c[j] >= mid[j]) if d > 0 else (A.c[j] <= mid[j])
            assert sim.exit_px[t] == pytest.approx(A.o[x] - d * 0.25)   # 1 tick of slippage (NQ)
        assert A.session[x] == A.session[e]


def test_signals_are_events_not_states(data15):
    """A run of closes outside the band gives one fade signal, at its first bar."""
    p = P(mode="fade", trigger="close", length=10, mult=1.0, cal_bars=100)
    L, _ = bt.signals(data15, p)
    _, _, lo = bt.bands_rth(data15, p)
    below = data15.close < lo
    runs = np.flatnonzero(below[1:] & below[:-1]) + 1      # 2nd+ bars of a run below the band
    assert len(runs) > 0
    assert not L[data15.rth_ah[runs]].any()


def test_integrity_catches_tampering(data15):
    p = P(mode="break", trigger="close", length=10, mult=1.0, exit="mid", cal_bars=100)
    sim = simulate_bb(data15, p, exec_config=EC, starting_equity=EQ0)
    assert len(sim.entry_idx) > 3 and bb_integrity.check_sim_integrity(sim, data15, EC, p) == []
    bad = replace(sim, entry_px=sim.entry_px.copy())
    bad.entry_px[0] -= 5 * sim.side[0]                    # a better fill than the next open
    assert "entry_fill_not_next_open" in bb_integrity.check_sim_integrity(bad, data15, EC, p)
    bad = replace(sim, signal_idx=sim.signal_idx.copy())
    bad.signal_idx[0] -= 3
    issues = bb_integrity.check_sim_integrity(bad, data15, EC, p)
    assert "trades_differ_from_reference" in issues
    bad = replace(sim, stop_level=sim.stop_level.copy())
    bad.stop_level[1] += 1.0
    assert "stop_not_per_rule" in bb_integrity.check_sim_integrity(bad, data15, EC, p)


@pytest.mark.parametrize("mode,trigger", [("fade", "reentry"), ("break", "close2")])
def test_truncation_invariance(bars, mode, trigger):
    p = P(mode=mode, trigger=trigger, length=10, mult=1.0, cal_bars=100, filter="adx")
    b15 = aggregate_all_hours(bars, 15)
    assert bb_integrity.truncation_invariance(b15, p, exec_config=EC) == []


def test_stress_knobs_run(data15):
    p = P(length=10, mult=1.0, cal_bars=100)
    base = simulate_bb(data15, p, exec_config=EC, starting_equity=EQ0)
    late = simulate_bb(data15, p, exec_config=EC, starting_equity=EQ0, entry_delay_bars=1)
    miss = simulate_bb(data15, p, exec_config=EC, starting_equity=EQ0, missed_entry_frac=0.5, stress_seed=3)
    assert late.stressed and miss.stressed
    assert len(miss.entry_idx) < len(base.entry_idx)
    assert bb_integrity.check_sim_integrity(late, data15, EC, p) == []   # stressed: rule checks only
    assert (late.entry_ah >= late.signal_idx + 2).all()


def test_local_moves():
    lc = LocalPerturbationCfg(int_rel=0.2, stop_atr_abs=0.5, band_mult_abs=0.25)
    moves = dict(local_perturbations_bb(P(length=20, mult=1.0, stop_atr=1.5), lc))
    assert set(moves) == {"length=16", "length=24", "mult=0.75", "mult=1.25", "stop_atr=1", "stop_atr=2"}
    moves = dict(local_perturbations_bb(P(length=10, mult=0.25, stop_atr=0.5), lc))
    assert "length=8" in moves and "length=12" in moves
    assert "mult=0.5" in moves and not any(k.startswith("mult=0.25") for k in moves)
    assert {k for k in moves if k.startswith("stop_atr")} == {"stop_atr=0.25", "stop_atr=1"}


def test_pullback_matches_literal_definition(data15):
    """trend_pullback: the first mid-band touch (low <= mid < close) within `length` bars after a close above
    the upper band, no touch in between; shorts mirror it."""
    p = P(mode="trend", trigger="pullback", length=10, mult=1.0, cal_bars=100)
    L, S = bt.signals(data15, p)
    mid, up, lo = bt.bands_rth(data15, p)
    c, h, l = data15.close, data15.high, data15.low
    n = len(c)
    want_L, want_S = np.zeros(n, bool), np.zeros(n, bool)
    for i in range(n):
        for side, want in ((1, want_L), (-1, want_S)):
            touch = (lambda j: l[j] <= mid[j] < c[j]) if side > 0 else (lambda j: c[j] < mid[j] <= h[j])
            out = (lambda j: c[j] > up[j]) if side > 0 else (lambda j: c[j] < lo[j])
            if not touch(i):
                continue
            j = i - 1
            while j >= 0 and i - j <= 10 and not out(j) and not touch(j):
                j -= 1
            if j >= 0 and i - j <= 10 and out(j):
                want[i] = True
    rth = data15.rth_ah
    assert (L[rth] == want_L).all() and (S[rth] == want_S).all()
    assert want_L.sum() > 5 and want_S.sum() > 5


def test_screen_config_universe():
    from src.strategies.bollinger.config import BollingerScreenConfig
    p = BBParams.from_config(BollingerScreenConfig(symbol="ES", setup="trend_pullback"))
    assert (p.mode, p.trigger, p.filter) == ("trend", "pullback", "none")


def test_v2_grid_and_params():
    from src.experiments.bb_grid import bb_grid_v2
    from src.strategies.bollinger.config import BollingerV2Config
    g = bb_grid_v2(("ES",))
    assert len(g) == 9216 and len({ce.config_id for ce in g}) == 9216
    p = BBParams.from_config(BollingerV2Config(symbol="ES", adx="lt20", slope="flat", atr="high", stop="atr2.5"))
    assert (p.mode, p.filter, p.adx_max, p.slope_flat, p.atr_high, p.stop_atr) == ("break", "none", 20.0, True, True, 2.5)
    p = BBParams.from_config(BollingerV2Config(symbol="ES"))
    assert (p.adx_max, p.slope_flat, p.atr_high) == (0.0, False, False)


def test_v2_regime_filters_match_definitions(data15):
    from src.features.adx import wilder_adx
    from src.strategies.bollinger.features import rolling_pct
    p = P(mode="break", trigger="close", length=10, mult=1.0, cal_bars=100)
    c, h, l = data15.close, data15.high, data15.low
    atr = pine.atr(h, l, c, 14)
    adx = wilder_adx(h, l, c, 14)
    mid, _ = bt.rolling_mean_sd(c, 10)
    slope = np.full(len(c), np.nan)
    slope[5:] = (mid[5:] - mid[:-5]) / (5 * atr[5:])
    apct = rolling_pct(atr, 500)
    i = 700
    assert apct[i] == pytest.approx(np.mean(atr[i - 499:i + 1] <= atr[i]))
    rth = data15.rth_ah
    for kw, want in ((dict(adx_max=20.0), adx < 20), (dict(slope_flat=True), np.abs(slope) < 0.05),
                     (dict(atr_high=True), apct > 2 / 3),
                     (dict(adx_max=25.0, slope_flat=True), (adx < 25) & (np.abs(slope) < 0.05))):
        L, S = bt.filter_ok(data15, replace(p, **kw))
        with np.errstate(invalid="ignore"):
            assert (L[rth] == want).all() and (S[rth] == want).all()
        assert want.sum() > 50


@pytest.mark.parametrize("trigger", ["close", "close2"])
def test_v2_simulator_matches_reference(data15, trigger):
    n = 0
    for kw in (dict(adx_max=20.0), dict(slope_flat=True), dict(atr_high=True), dict(adx_max=25.0, slope_flat=True)):
        for ex in ("mid", "opposite", "eod"):
            p = P(mode="break", trigger=trigger, length=10, mult=0.75, exit=ex, stop_atr=2.5, cal_bars=100, **kw)
            sim = simulate_bb(data15, p, exec_config=EC, starting_equity=EQ0)
            assert bb_integrity.check_sim_integrity(sim, data15, EC, p) == []
            n += len(sim.entry_idx)
    assert n > 20


def test_v2_local_moves():
    lc = LocalPerturbationCfg(int_rel=0.2, stop_atr_abs=0.5, band_mult_abs=0.25, adx_abs=2.5)
    moves = dict(local_perturbations_bb(P(length=20, mult=0.75, stop_atr=2.5, adx_max=20.0), lc))
    assert {"adx_max=17.5", "adx_max=22.5", "mult=0.5", "mult=1", "stop_atr=2", "stop_atr=3"} <= set(moves)
    assert not any(k.startswith("adx") for k in dict(local_perturbations_bb(P(adx_max=0.0), lc)))
