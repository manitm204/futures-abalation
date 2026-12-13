"""Deterministic checks for the value-area ("80% rule") family: the grid, the profiles / POC / value area
against literal loops, the width-matched range control, the simulator against the bar-by-bar reference loop over
a broad sample of configs, hand-checked entry and exit rules, the integrity checks catching tampering,
causality, the roll skip, the stress knobs and the stage-4 local moves. Synthetic data only."""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
from datetime import date, timedelta

import numpy as np
import polars as pl
import pytest
import yaml

from src.experiments import va_integrity
from src.experiments.funnel_config import LocalPerturbationCfg
from src.experiments.funnel_robustness import local_perturbations_va, perturbations_va
from src.experiments.funnel_config import PerturbationCfg
from src.experiments.va_grid import va_grid_v1
from src.strategies.value_area import backtest as bt
from src.strategies.value_area.backtest import VAData, VAParams, aggregate_all_hours, simulate_va
from src.strategies.value_area.config import ValueAreaV1Config
from src.utils.config_models import ExecutionConfig
from tests.unit.test_fibonacci import synthetic_1m

EC = ExecutionConfig(**yaml.safe_load(open("configs/execution/futures.yaml")))
EQ0 = EC.starting_equity
DAYS = tuple(d for d in (date(2024, 1, 8) + timedelta(days=i) for i in range(60)) if d.weekday() < 5)
CAL = 8          # short width calibration so the synthetic sample trades


def _bars(seed: int) -> pl.DataFrame:
    b = synthetic_1m(DAYS, seed=seed)
    rng = np.random.default_rng(seed + 100)
    return b.with_columns(pl.Series("volume", rng.integers(1, 400, b.height)))


@pytest.fixture(scope="module")
def bars():
    return _bars(5)


@pytest.fixture(scope="module")
def data(bars):
    return VAData(aggregate_all_hours(bars, 1))


def P(**kw) -> VAParams:
    base = dict(symbol="ES", timeframe="1min", profile="vol", va_pct=0.7, accept_m=30, accept_n=1, window=270,
                open_loc="any", prior_close="any", target="far", stop_kind="ext", stop_f=0.0, invalidate=False,
                cal_sessions=CAL)
    base.update(kw)
    return VAParams(**base)


def test_grid_size_and_params():
    g = va_grid_v1(("ES",))
    assert len(g) == 5184
    assert len({ce.config_id for ce in g}) == 5184
    p = VAParams.from_config(ValueAreaV1Config(symbol="ES", accept="2x30m", stop="va0.25", invalidate="on", va=0.6))
    assert (p.accept_m, p.accept_n, p.stop_kind, p.stop_f, p.invalidate, p.va_pct) == (30, 2, "va", 0.25, True, 0.6)
    p = VAParams.from_config(ValueAreaV1Config(symbol="ES", accept="5m", stop="ext"))
    assert (p.accept_m, p.accept_n, p.stop_kind, p.stop_f, p.setup) == (5, 1, "ext", 0.0, "5m")


def test_needs_one_minute_bars(bars):
    with pytest.raises(ValueError):
        VAData(aggregate_all_hours(bars, 5))


# ------------------------------------------------------------------------------------------------
# profiles against literal loops
# ------------------------------------------------------------------------------------------------

def _literal_profile(data: VAData, t: int, kind: str, tick: float = 0.25) -> dict[int, float]:
    a, b = int(data.day_start_idx[t]), int(data.day_end_idx[t])
    prof: dict[int, float] = {}
    items = []
    if kind == "vol":
        for i in range(a, b + 1):
            items.append((round(data.low[i] / tick), round(data.high[i] / tick), data.volume[i]))
    else:   # tpo: one mark per tick per 30-minute bracket
        brackets: dict[int, list[int]] = {}
        for i in range(a, b + 1):
            k = int(data.fo[i]) // 30
            lo, hi = round(data.low[i] / tick), round(data.high[i] / tick)
            if k in brackets:
                brackets[k] = [min(brackets[k][0], lo), max(brackets[k][1], hi)]
            else:
                brackets[k] = [lo, hi]
        items = [(lo, hi, 1.0) for lo, hi in brackets.values()]
    for lo, hi, w in items:
        for x in range(lo, hi + 1):
            prof[x] = prof.get(x, 0.0) + w / (hi - lo + 1)
    return prof


def _literal_value_area(prof: dict[int, float], pct: float) -> tuple[int, int, int]:
    """(POC tick, VAL tick, VAH tick) straight from the rule in config.py."""
    lo_t, hi_t = min(prof), max(prof)
    vals = {x: round(prof.get(x, 0.0), 6) for x in range(lo_t, hi_t + 1)}
    mx = max(vals.values())
    mid = (lo_t + hi_t) / 2
    poc = sorted((x for x in vals if vals[x] == mx), key=lambda x: (abs(x - mid), x))[0]
    total = sum(vals.values())
    lo = hi = poc
    acc = vals[poc]
    while acc / total < pct - 1e-12:
        up = vals.get(hi + 1, -1.0) if hi < hi_t else -1.0
        dn = vals.get(lo - 1, -1.0) if lo > lo_t else -1.0
        if up > dn:
            hi += 1
            acc += up
        elif dn > up:
            lo -= 1
            acc += dn
        else:
            hi += 1
            lo -= 1
            acc += up + dn
    return poc, lo, hi


@pytest.mark.parametrize("kind", ["vol", "tpo"])
def test_profiles_and_value_area_match_literal_loops(data, kind):
    core = bt.profile_core(data, kind, 0.25)
    for t in (0, 7, len(core) - 1):
        lit = _literal_profile(data, t, kind)
        base, pi, *_ = core[t]
        a, b = int(data.day_start_idx[t]), int(data.day_end_idx[t])
        lo_t = round(data.low[a:b + 1].min() / 0.25)
        _, prof = bt.session_profile(*_inputs(data, t, kind))
        assert base == lo_t
        for x, v in lit.items():
            assert prof[x - base] == pytest.approx(v, abs=2e-6)
        for pct in (0.6, 0.7):
            poc, lo, hi = _literal_value_area(lit, pct)
            vah, val, pc = bt._va_from_core(core, pct, 0.25)
            assert (pc[t], val[t], vah[t]) == (poc * 0.25, lo * 0.25, hi * 0.25)


def _inputs(data, t, kind):
    a, b = int(data.day_start_idx[t]), int(data.day_end_idx[t])
    lo = np.rint(data.low[a:b + 1] / 0.25).astype(np.int64)
    hi = np.rint(data.high[a:b + 1] / 0.25).astype(np.int64)
    if kind == "vol":
        return lo, hi, data.volume[a:b + 1]
    br = data.fo[a:b + 1] // 30
    st = np.flatnonzero(np.r_[True, br[1:] != br[:-1]])
    return np.minimum.reduceat(lo, st), np.maximum.reduceat(hi, st), np.ones(len(st))


def test_poc_ties_go_to_the_middle_then_lower():
    assert bt.poc_index(np.array([5.0, 1.0, 5.0, 1.0, 5.0])) == 2
    assert bt.poc_index(np.array([5.0, 5.0, 1.0, 5.0])) == 1        # middle 1.5: bins 1 and 2 tie -> lower
    L, H, C = bt.expansion(np.array([1.0, 2.0, 4.0, 2.0, 1.0]), 2)
    assert (L[1], H[1]) == (1, 3) and C[1] == pytest.approx(0.8)       # a tie adds both sides


def test_range_control_is_width_matched(data):
    p = P(profile="range", va_pct=0.7)
    lv = bt.levels(data, p)
    vh, vl, _ = bt._va_from_core(bt.profile_core(data, "vol", 0.25), 0.7, 0.25)
    rng = data.s_high - data.s_low
    ratio = (vh - vl) / rng
    for t in range(CAL - 1, data.n_sess):
        c = np.median(ratio[t - CAL + 1:t + 1])
        mid = (data.s_high[t] + data.s_low[t]) / 2
        assert lv["vah"][t] == pytest.approx(mid + c * rng[t] / 2) and lv["val"][t] == pytest.approx(mid - c * rng[t] / 2)
        assert lv["poc"][t] == pytest.approx(mid)
    assert not lv["ok"][:CAL - 1].any() and lv["ok"][CAL - 1:].all()
    # every profile type shares the warm-up
    assert (bt.levels(data, P(profile="tpo"))["ok"] == lv["ok"]).all()


# ------------------------------------------------------------------------------------------------
# the simulator against the reference loop
# ------------------------------------------------------------------------------------------------

def _sample_params(n: int, seed: int) -> list[VAParams]:
    g = va_grid_v1(("ES",))
    rng = np.random.default_rng(seed)
    return [replace(VAParams.from_config(g[i].config), cal_sessions=CAL) for i in rng.choice(len(g), n, replace=False)]


def test_simulator_matches_reference_over_many_configs(data):
    kinds: Counter = Counter()
    sides: Counter = Counter()
    n_traded = 0
    for p in _sample_params(150, 1):
        sim = simulate_va(data, p, exec_config=EC, starting_equity=EQ0)
        assert va_integrity.check_sim_integrity(sim, data, EC, p) == [], p
        kinds.update(sim.exit_reason.tolist())
        sides.update(sim.side.tolist())
        n_traded += len(sim.entry_idx) > 0
    assert n_traded > 50
    assert set(kinds) == {"target_exit", "signal_exit", "eod_exit", "stop_exit"}
    assert sides[1] > 0 and sides[-1] > 0


@pytest.mark.parametrize("accept_m,accept_n", [(1, 1), (5, 1), (30, 1), (30, 2)])
@pytest.mark.parametrize("profile", ["vol", "tpo", "range"])
def test_every_acceptance_and_profile(data, accept_m, accept_n, profile):
    p = P(profile=profile, accept_m=accept_m, accept_n=accept_n, invalidate=True, target="poc")
    sim = simulate_va(data, p, exec_config=EC, starting_equity=EQ0)
    assert va_integrity.check_sim_integrity(sim, data, EC, p) == []


def test_entries_follow_the_rules(data):
    p = P(accept_m=30, accept_n=2, target="far", stop_kind="va", stop_f=0.5)
    sim = simulate_va(data, p, exec_config=EC, starting_equity=EQ0)
    st = bt.setups(data, p)
    assert len(sim.entry_idx) > 0
    for n in range(len(sim.entry_idx)):
        t = int(sim.session_idx[n])
        d = int(sim.side[n])
        vah, val = st["vah"][t], st["val"][t]
        o = data.s_open[t]
        assert (o < val) if d > 0 else (o > vah)                           # opened outside value
        k = int(data.pos_of[sim.signal_idx[n]])
        assert data.fo[k] % 30 == 29 and val <= data.close[k] <= vah       # a 30-minute bracket close inside
        assert val <= data.close[k - 30] <= vah                            # ... after another one
        assert data.fo[k] + 1 <= p.window
        assert sim.entry_ah[n] == sim.signal_idx[n] + 1                    # next open
        assert sim.stop_level[n] == pytest.approx(sim.entry_base[n] - d * 0.5 * (vah - val))
        assert sim.target_level[n] == (vah if d > 0 else val)
    assert len(set(sim.session_idx.tolist())) == len(sim.session_idx)      # one trade a session


def _rep(sim, **kw):
    """dataclasses.replace that keeps the engine's extra attributes (target_level, session_idx)."""
    out = replace(sim, **kw)
    out.target_level, out.session_idx = sim.target_level, sim.session_idx
    return out


def test_integrity_catches_tampering(data):
    p = P(accept_m=5, target="poc", invalidate=True)
    sim = simulate_va(data, p, exec_config=EC, starting_equity=EQ0)
    assert len(sim.entry_idx) > 3 and va_integrity.check_sim_integrity(sim, data, EC, p) == []
    bad = _rep(sim, entry_px=sim.entry_px.copy())
    bad.entry_px[0] -= 5 * sim.side[0]
    assert "entry_fill_not_next_open" in va_integrity.check_sim_integrity(bad, data, EC, p)
    bad = _rep(sim, signal_idx=sim.signal_idx.copy())
    bad.signal_idx[0] -= 1
    assert "trades_differ_from_reference" in va_integrity.check_sim_integrity(bad, data, EC, p)
    bad = _rep(sim, stop_level=sim.stop_level.copy())
    bad.stop_level[1] += 1.0
    assert "stop_not_per_rule" in va_integrity.check_sim_integrity(bad, data, EC, p)
    bad = _rep(sim, exit_px=sim.exit_px.copy())
    i = int(np.flatnonzero(sim.exit_reason == "target_exit")[0])
    bad.exit_px[i] += 10 * sim.side[i]
    assert "target_fill_better_than_rule" in va_integrity.check_sim_integrity(bad, data, EC, p)


@pytest.mark.parametrize("profile,accept_n", [("vol", 2), ("range", 1)])
def test_truncation_invariance(bars, profile, accept_n):
    p = P(profile=profile, accept_m=30, accept_n=accept_n, target="poc", invalidate=True)
    assert va_integrity.truncation_invariance(aggregate_all_hours(bars, 1), p, exec_config=EC) == []


def test_first_session_after_a_roll_is_skipped(bars):
    d = VAData(aggregate_all_hours(bars, 1))
    p = P(accept_m=1)
    base = bt.setups(d, p)["side"]
    t = int(np.flatnonzero(base)[3])                      # a session that has a setup
    cut = d.days[t]
    rolled = bars.with_columns(pl.when(pl.col("session_date_ny") >= cut).then(5.0).otherwise(0.0)
                               .alias("price_adjustment"))
    d2 = VAData(aggregate_all_hours(rolled, 1))
    assert d2.roll_before[t] and d2.roll_before.sum() == 1
    s2 = bt.setups(d2, p)["side"]
    assert s2[t] == 0 and (np.delete(s2, t) == np.delete(base, t)).all()


def test_stress_knobs_run(data):
    p = P(accept_m=5, target="poc")
    base = simulate_va(data, p, exec_config=EC, starting_equity=EQ0)
    late = simulate_va(data, p, exec_config=EC, starting_equity=EQ0, entry_delay_bars=1)
    miss = simulate_va(data, p, exec_config=EC, starting_equity=EQ0, missed_entry_frac=0.5, stress_seed=3)
    assert late.stressed and miss.stressed
    assert len(miss.entry_idx) < len(base.entry_idx)
    assert va_integrity.check_sim_integrity(late, data, EC, p) == []   # stressed: rule checks only
    assert (late.entry_ah == late.signal_idx + 2).all()


def test_local_moves_and_perturbations():
    lc = LocalPerturbationCfg(int_rel=0.2, stop_atr_abs=0.0, va_pct_abs=0.05, window_abs=30, stop_f_abs=0.1)
    moves = dict(local_perturbations_va(P(va_pct=0.7, accept_m=30, window=120, stop_kind="va", stop_f=0.25), lc))
    assert set(moves) == {"va=0.65", "va=0.75", "window=90", "window=150", "accept_m=24", "accept_m=36",
                          "stop_f=0.15", "stop_f=0.35"}
    moves = dict(local_perturbations_va(P(va_pct=0.6, accept_m=1, window=270, stop_kind="ext"), lc))
    assert set(moves) == {"va=0.55", "va=0.65", "window=240", "window=300", "accept_m=2", "stop_f=0.1"}
    moves = dict(local_perturbations_va(P(accept_m=5), lc))
    assert {k for k in moves if k.startswith("accept")} == {"accept_m=4", "accept_m=6"}
    ps = perturbations_va(P(stop_kind="va", stop_f=0.5), config_id="x", base_seed=1,
                          pcfg=PerturbationCfg(n_per_config=20, integer_rel_step=0.15, float_rel_step=0.1))
    assert len(ps) == 20 and all(0.3 <= q.va_pct <= 0.95 and q.profile == "vol" for q in ps)
    assert len({(q.va_pct, q.window, q.accept_m, q.stop_f) for q in ps}) == 20


# ------------------------------------------------------------------------------------------------
# v2: side, open distance, the beyond target, the v2 grids
# ------------------------------------------------------------------------------------------------

def test_v2_grid_sizes_and_params():
    from src.experiments.va_grid import va_grid_v2, va_grid_v2_rty
    from src.strategies.value_area.config import ValueAreaV2Config
    assert len(va_grid_v2(("NQ",))) == 15552 and len({c.config_id for c in va_grid_v2(("NQ",))}) == 15552
    g = va_grid_v2_rty(("RTY",))
    assert len(g) == 5184 and {c.config.invalidate for c in g} == {"off"}
    assert {c.config.accept for c in g} == {"1m", "5m", "30m", "2x30m"}
    p = VAParams.from_config(ValueAreaV2Config(symbol="ES", accept="60m", stop="va1.0", side="short",
                                               open_dist="far", target="beyond", va=0.5))
    assert (p.accept_m, p.accept_n, p.stop_kind, p.stop_f, p.side_mode, p.open_dist, p.target, p.va_pct,
            p.open_loc, p.prior_close) == (60, 1, "va", 1.0, "short", "far", "beyond", 0.5, "any", "any")


def test_v2_side_and_open_distance_split_the_setups(data):
    both = bt.setups(data, P())["side"]
    lng = bt.setups(data, P(side_mode="long"))["side"]
    sht = bt.setups(data, P(side_mode="short"))["side"]
    assert (lng >= 0).all() and (sht <= 0).all() and (lng + sht == both).all() and (both != 0).sum() > 5
    near = bt.setups(data, P(open_dist="near"))
    far = bt.setups(data, P(open_dist="far"))
    assert ((near["side"] != 0) & (far["side"] != 0)).sum() == 0
    assert ((near["side"] != 0) | (far["side"] != 0)).sum() == (both != 0).sum()
    st = bt.setups(data, P())
    o, w = data.s_open, st["vah"] - st["val"]
    dist = np.where(both > 0, st["val"] - o, o - st["vah"])
    on = near["side"] != 0
    assert (dist[on] <= 0.5 * w[on] + 1e-12).all() and (dist[far["side"] != 0] > 0.5 * w[far["side"] != 0]).all()


def test_v2_beyond_target_and_reference(data):
    p = P(target="beyond", stop_kind="va", stop_f=1.0)
    sim = simulate_va(data, p, exec_config=EC, starting_equity=EQ0)
    st = bt.setups(data, p)
    for n in range(len(sim.entry_idx)):
        t, d = int(sim.session_idx[n]), int(sim.side[n])
        vah, val = st["vah"][t], st["val"][t]
        want = vah + 0.5 * (vah - val) if d > 0 else val - 0.5 * (vah - val)
        assert abs(sim.target_level[n] - want) < 1e-9
    assert va_integrity.check_sim_integrity(sim, data, EC, p) == []


def test_v2_simulator_matches_reference_over_many_configs(data):
    from src.experiments.va_grid import va_grid_v2, va_grid_v2_rty
    rng = np.random.default_rng(7)
    n_traded, sides, modes = 0, Counter(), Counter()
    for grid in (va_grid_v2(("ES",)), va_grid_v2_rty(("ES",))):
        for i in rng.choice(len(grid), 80, replace=False):
            p = replace(VAParams.from_config(grid[i].config), cal_sessions=CAL)
            sim = simulate_va(data, p, exec_config=EC, starting_equity=EQ0)
            assert va_integrity.check_sim_integrity(sim, data, EC, p) == [], p
            n_traded += len(sim.entry_idx) > 0
            modes[p.side_mode] += 1
            if p.side_mode == "long":
                assert (sim.side > 0).all()
            if p.side_mode == "short":
                assert (sim.side < 0).all()
            sides.update(sim.side.tolist())
    assert n_traded > 40 and sides[1] > 0 and sides[-1] > 0 and len(modes) == 3


def test_v2_local_moves():
    lc = LocalPerturbationCfg(int_rel=0.2, stop_atr_abs=0.0, va_pct_abs=0.05, window_abs=30, stop_f_abs=0.1,
                              open_dist_f_abs=0.1, target_f_abs=0.1)
    moves = dict(local_perturbations_va(P(accept_m=60, window=120, stop_kind="va", stop_f=1.0, target="beyond",
                                          open_dist="near", side_mode="short"), lc))
    assert set(moves) == {"va=0.65", "va=0.75", "window=90", "window=150", "accept_m=48", "accept_m=72",
                          "stop_f=0.9", "stop_f=1.1", "open_dist_f=0.4", "open_dist_f=0.6", "target_f=0.4",
                          "target_f=0.6"}
    assert all(q.side_mode == "short" for q in moves.values())
    assert not any(k.startswith(("open_dist", "target_f")) for k in dict(local_perturbations_va(P(), lc)))


def test_v3_grid_zn_6e():
    """v3 (ZN / 6E): 864 configs, the v2 config class, invalidation off, open_dist any / far only."""
    from collections import Counter

    from src.experiments.va_grid import va_grid_v3

    g = va_grid_v3(("ZN",))
    assert len(g) == 864 == len({e.config_id for e in g})
    c = [e.config for e in g]
    assert {x.invalidate for x in c} == {"off"} and {x.open_dist for x in c} == {"any", "far"}
    assert Counter(x.profile for x in c) == {"vol": 288, "tpo": 288, "range": 288}
    assert {x.accept for x in c} == {"15m", "30m", "60m"} and {x.target for x in c} == {"far", "eod"}
