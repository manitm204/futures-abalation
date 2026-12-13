"""Deterministic checks for the gap-fade family: the grid, the ATR / gap / setups against literal loops, the
simulator against the bar-by-bar reference loop over a broad sample of configs, hand-checked entry and exit rules,
the integrity checks catching tampering, causality, the roll skip, the stress knobs and the stage-4 local moves.
Synthetic data only."""

from __future__ import annotations

import math
from collections import Counter
from dataclasses import replace
from datetime import date, timedelta

import numpy as np
import polars as pl
import pytest
import yaml

from src.experiments import gf_integrity
from src.experiments.funnel_config import LocalPerturbationCfg, PerturbationCfg
from src.experiments.funnel_robustness import local_perturbations_gf, perturbations_gf
from src.experiments.gf_grid import gf_grid_v1
from src.strategies.gap_fade import backtest as bt
from src.strategies.gap_fade.backtest import GFData, GFParams, aggregate_all_hours, simulate_gf
from src.strategies.gap_fade.config import GapFadeV1Config
from src.utils.config_models import ExecutionConfig
from tests.unit.test_fibonacci import synthetic_1m

EC = ExecutionConfig(**yaml.safe_load(open("configs/execution/futures.yaml")))
EQ0 = EC.starting_equity
DAYS = tuple(d for d in (date(2024, 1, 8) + timedelta(days=i) for i in range(110)) if d.weekday() < 5)


def _bars(seed: int) -> pl.DataFrame:
    """synthetic_1m with a calmer overnight (so gaps of 0.1 - 1.5 ATR are common, as in the real indexes)."""
    b = synthetic_1m(DAYS, seed=seed)
    rth = b["is_regular_session"].to_numpy()
    step = np.diff(b["close"].to_numpy(), prepend=b["open"][0])
    step = np.where(rth, step, np.round(step * 0.35 / 0.25) * 0.25)
    close = b["open"][0] + np.cumsum(step)
    opn = np.concatenate([[b["open"][0]], close[:-1]])
    hi = np.maximum(opn, close) + 0.5
    lo = np.minimum(opn, close) - 0.5
    return b.with_columns(pl.Series("open", opn), pl.Series("close", close), pl.Series("high", hi), pl.Series("low", lo))


@pytest.fixture(scope="module")
def bars():
    return _bars(11)


@pytest.fixture(scope="module")
def data(bars):
    return GFData(aggregate_all_hours(bars, 1))


def P(**kw) -> GFParams:
    base = dict(symbol="ES", timeframe="1min", anchor="pc", gap_min=0.1, gap_max=math.inf, gap_loc="any",
                entry_kind="open", entry_m=1, fill_f=1.0, stop_kind="atr", stop_f=0.5, exit_min=120)
    base.update(kw)
    return GFParams(**base)


def test_grid_size_and_params():
    g = gf_grid_v1(("ES",))
    assert len(g) == 11664
    assert len({ce.config_id for ce in g}) == 11664
    p = GFParams.from_config(GapFadeV1Config(symbol="ES", entry="conf15", stop="atr0.25", target="half", exit="eod",
                                             gap_max="none", gap_min=0.4))
    assert (p.entry_kind, p.entry_m, p.stop_kind, p.stop_f, p.fill_f, p.exit_min, p.gap_max, p.gap_min) == \
        ("conf", 15, "atr", 0.25, 0.5, None, math.inf, 0.4)
    p = GFParams.from_config(GapFadeV1Config(symbol="ES", entry="open", stop="ext", target="none", exit="60m"))
    assert (p.entry_kind, p.entry_m, p.stop_kind, p.stop_f, p.exit_min, p.setup) == ("open", 1, "ext", 0.0, 60, "open")
    assert math.isnan(p.fill_f)
    p = GFParams.from_config(GapFadeV1Config(symbol="ES", entry="brk15"))
    assert (p.entry_kind, p.entry_m, p.setup) == ("brk", 15, "brk15")


def test_needs_one_minute_bars(bars):
    with pytest.raises(ValueError):
        GFData(aggregate_all_hours(bars, 5))


def test_atr_gap_and_setups_match_literal_loops(data):
    atr = data.atr(14)
    n = data.n_sess
    for t in range(n):
        if t < 15:
            assert math.isnan(atr[t])
            continue
        trs = []
        for s in range(t - 14, t):
            a, b = int(data.day_start_idx[s]), int(data.day_end_idx[s])
            pa, pb = int(data.day_start_idx[s - 1]), int(data.day_end_idx[s - 1])
            h, lo, pc = max(data.high[a:b + 1]), min(data.low[a:b + 1]), data.close[pb]
            trs.append(max(h, pc) - min(lo, pc))
        assert atr[t] == pytest.approx(sum(trs) / 14, rel=1e-12)
    sizes = []
    for anchor in ("pc", "mid"):
        for loc in ("any", "inside", "outside"):
            p = P(anchor=anchor, gap_loc=loc, gap_min=0.25, gap_max=1.0)
            st = bt.setups(data, p)
            for t in range(16, n):
                a = int(data.day_start_idx[t])
                pa, pb = int(data.day_start_idx[t - 1]), int(data.day_end_idx[t - 1])
                ph, pl_ = max(data.high[pa:pb + 1]), min(data.low[pa:pb + 1])
                anc = data.close[pb] if anchor == "pc" else (ph + pl_) / 2
                o = data.open[a]
                size = abs(o - anc) / atr[t]
                sizes.append(size)
                ok = 0.25 <= size <= 1.0 and (loc == "any" or (loc == "inside") == (pl_ <= o <= ph))
                want = (1 if o < anc else -1) if ok else 0
                assert st["side"][t] == want, (anchor, loc, t)
    sizes = np.array(sizes)
    assert ((sizes > 0.1) & (sizes < 1.0)).mean() > 0.3     # the synthetic gaps cover the grid's range


def _sample_params(n: int, seed: int) -> list[GFParams]:
    g = gf_grid_v1(("ES",))
    rng = np.random.default_rng(seed)
    return [GFParams.from_config(g[i].config) for i in rng.choice(len(g), n, replace=False)]


def test_simulator_matches_reference_over_many_configs(data):
    kinds: Counter = Counter()
    sides: Counter = Counter()
    setups: Counter = Counter()
    n_traded = 0
    for p in _sample_params(200, 1):
        sim = simulate_gf(data, p, exec_config=EC, starting_equity=EQ0)
        assert gf_integrity.check_sim_integrity(sim, data, EC, p) == [], p
        kinds.update(sim.exit_reason.tolist())
        sides.update(sim.side.tolist())
        setups.update(sim.setup.tolist())
        n_traded += len(sim.entry_idx) > 0
    assert n_traded > 100
    assert set(kinds) == {"target_exit", "time_exit", "eod_exit", "stop_exit"}
    assert sides[1] > 0 and sides[-1] > 0
    assert set(setups) == {"open", "conf5", "conf15", "brk15"}


@pytest.mark.parametrize("entry", ["open", "conf5", "conf15", "brk15"])
@pytest.mark.parametrize("anchor", ["pc", "mid"])
@pytest.mark.parametrize("stop", [("ext", 0.0), ("atr", 0.25)])
def test_every_entry_anchor_and_stop(data, entry, anchor, stop):
    from src.strategies.gap_fade.config import split_entry
    kind, m = split_entry(entry)
    p = P(entry_kind=kind, entry_m=m, anchor=anchor, stop_kind=stop[0], stop_f=stop[1], fill_f=0.5, exit_min=60)
    sim = simulate_gf(data, p, exec_config=EC, starting_equity=EQ0)
    assert gf_integrity.check_sim_integrity(sim, data, EC, p) == []


def test_entries_follow_the_rules(data):
    for kind, m in (("open", 1), ("conf", 5), ("brk", 15)):
        p = P(entry_kind=kind, entry_m=m, stop_kind="atr", stop_f=0.5, fill_f=1.0, exit_min=120)
        sim = simulate_gf(data, p, exec_config=EC, starting_equity=EQ0)
        st = bt.setups(data, p)
        assert len(sim.entry_idx) > 3, kind
        for n in range(len(sim.entry_idx)):
            t = int(sim.session_idx[n])
            d = int(sim.side[n])
            a = int(data.day_start_idx[t])
            o, anc = data.open[a], st["anchor"][t]
            assert d == (1 if o < anc else -1)                                 # against the gap
            k = int(data.pos_of[sim.signal_idx[n]])
            if kind == "open":
                assert k == a
            elif kind == "conf":
                assert data.fo[k] == 4 and d * (data.close[k] - o) > 0        # first 5-min close back toward it
            else:
                hi, lo = data.high[a:a + 15].max(), data.low[a:a + 15].min()
                assert data.fo[k] >= 15 and data.fo[k] + 1 <= 45
                assert (data.close[k] > hi) if d > 0 else (data.close[k] < lo)
                assert not any(((data.close[j] > hi) if d > 0 else (data.close[j] < lo)) for j in range(a + 15, k))
            assert sim.entry_ah[n] == sim.signal_idx[n] + 1                    # next open
            assert sim.stop_level[n] == pytest.approx(sim.entry_base[n] - d * 0.5 * st["atr"][t])
            assert sim.target_level[n] == pytest.approx(anc)                   # full fill = the prior close
            if sim.exit_reason[n] == "time_exit":
                x = int(sim.exit_ah[n])
                assert data.from_open[x] >= 120 and data.from_open[x - 1] < 120
        assert len(set(sim.session_idx.tolist())) == len(sim.session_idx)      # one trade a session


def test_half_target_and_no_target(data):
    p = P(fill_f=0.5, exit_min=None)
    sim = simulate_gf(data, p, exec_config=EC, starting_equity=EQ0)
    st = bt.setups(data, p)
    for n in range(len(sim.entry_idx)):
        t = int(sim.session_idx[n])
        o = data.open[int(data.day_start_idx[t])]
        assert sim.target_level[n] == pytest.approx(o + sim.side[n] * 0.5 * st["gap"][t])
    assert "time_exit" not in set(sim.exit_reason.tolist())
    p = P(fill_f=math.nan, exit_min=60)
    sim = simulate_gf(data, p, exec_config=EC, starting_equity=EQ0)
    assert np.isnan(sim.target_level).all() and "target_exit" not in set(sim.exit_reason.tolist())
    assert gf_integrity.check_sim_integrity(sim, data, EC, p) == []


def test_side_modes_split_the_setups(data):
    both = bt.setups(data, P())["side"]
    lng = bt.setups(data, P(side_mode="long"))["side"]
    sht = bt.setups(data, P(side_mode="short"))["side"]
    assert (lng == np.where(both > 0, 1, 0)).all() and (sht == np.where(both < 0, -1, 0)).all()
    assert (both > 0).sum() > 3 and (both < 0).sum() > 3


def _rep(sim, **kw):
    """dataclasses.replace that keeps the engine's extra attributes (target_level, session_idx)."""
    out = replace(sim, **kw)
    out.target_level, out.session_idx = sim.target_level, sim.session_idx
    return out


def test_integrity_catches_tampering(data):
    p = P(fill_f=0.5, exit_min=60)
    sim = simulate_gf(data, p, exec_config=EC, starting_equity=EQ0)
    assert len(sim.entry_idx) > 3 and gf_integrity.check_sim_integrity(sim, data, EC, p) == []
    bad = _rep(sim, entry_px=sim.entry_px.copy())
    bad.entry_px[0] -= 5 * sim.side[0]
    assert "entry_fill_not_next_open" in gf_integrity.check_sim_integrity(bad, data, EC, p)
    bad = _rep(sim, signal_idx=sim.signal_idx.copy())
    bad.signal_idx[0] += 1
    assert "trades_differ_from_reference" in gf_integrity.check_sim_integrity(bad, data, EC, p)
    bad = _rep(sim, stop_level=sim.stop_level.copy())
    bad.stop_level[1] += 1.0
    assert "stop_not_per_rule" in gf_integrity.check_sim_integrity(bad, data, EC, p)
    bad = _rep(sim, exit_px=sim.exit_px.copy())
    i = int(np.flatnonzero(sim.exit_reason == "target_exit")[0])
    bad.exit_px[i] += 10 * sim.side[i]
    assert "target_fill_better_than_rule" in gf_integrity.check_sim_integrity(bad, data, EC, p)
    i = int(np.flatnonzero(sim.exit_reason == "time_exit")[0])
    bad = _rep(sim, exit_ah=sim.exit_ah.copy())
    bad.exit_ah[i] += 1
    assert "time_exit_not_at_exit_time" in gf_integrity.check_sim_integrity(bad, data, EC, p)


@pytest.mark.parametrize("anchor,kind,m", [("pc", "brk", 15), ("mid", "conf", 5)])
def test_truncation_invariance(bars, anchor, kind, m):
    p = P(anchor=anchor, entry_kind=kind, entry_m=m, fill_f=0.5, exit_min=None)
    assert gf_integrity.truncation_invariance(aggregate_all_hours(bars, 1), p, exec_config=EC) == []


def test_first_session_after_a_roll_is_skipped(bars):
    d = GFData(aggregate_all_hours(bars, 1))
    p = P()
    base = bt.setups(d, p)["side"]
    t = int(np.flatnonzero(base)[3])                      # a session that has a setup
    cut = d.days[t]
    rolled = bars.with_columns(pl.when(pl.col("session_date_ny") >= cut).then(5.0).otherwise(0.0)
                               .alias("price_adjustment"))
    d2 = GFData(aggregate_all_hours(rolled, 1))
    assert d2.roll_before[t] and d2.roll_before.sum() == 1
    s2 = bt.setups(d2, p)["side"]
    assert s2[t] == 0 and (np.delete(s2, t) == np.delete(base, t)).all()


def test_stress_knobs_run(data):
    p = P(entry_kind="conf", entry_m=5)
    base = simulate_gf(data, p, exec_config=EC, starting_equity=EQ0)
    late = simulate_gf(data, p, exec_config=EC, starting_equity=EQ0, entry_delay_bars=1)
    miss = simulate_gf(data, p, exec_config=EC, starting_equity=EQ0, missed_entry_frac=0.5, stress_seed=3)
    assert late.stressed and miss.stressed
    assert len(miss.entry_idx) < len(base.entry_idx)
    assert gf_integrity.check_sim_integrity(late, data, EC, p) == []   # stressed: rule checks only
    assert (late.entry_ah == late.signal_idx + 2).all()


def test_local_moves_and_perturbations():
    lc = LocalPerturbationCfg(int_rel=0.2, stop_atr_abs=0.0, gap_atr_abs=0.05, stop_f_abs=0.1, exit_abs=30,
                              fill_f_abs=0.1)
    moves = dict(local_perturbations_gf(P(gap_min=0.25, gap_max=1.0, entry_kind="conf", entry_m=15,
                                          stop_kind="atr", stop_f=0.5, exit_min=60, fill_f=0.5), lc))
    assert set(moves) == {"gap_min=0.2", "gap_min=0.3", "gap_max=0.8", "gap_max=1.2", "entry_m=12", "entry_m=18",
                          "stop_f=0.4", "stop_f=0.6", "exit_min=30", "exit_min=90", "fill_f=0.4", "fill_f=0.6"}
    moves = dict(local_perturbations_gf(P(gap_min=0.1, entry_kind="open", stop_kind="ext", stop_f=0.0,
                                          exit_min=None, fill_f=math.nan), lc))
    assert set(moves) == {"gap_min=0.05", "gap_min=0.15", "stop_f=0.1"}
    moves = dict(local_perturbations_gf(P(entry_kind="conf", entry_m=5), lc))
    assert {k for k in moves if k.startswith("entry")} == {"entry_m=4", "entry_m=6"}
    ps = perturbations_gf(P(gap_max=1.0, entry_kind="brk", entry_m=15, exit_min=120, fill_f=0.5), config_id="x",
                          base_seed=1, pcfg=PerturbationCfg(n_per_config=20, integer_rel_step=0.15, float_rel_step=0.1))
    assert len(ps) == 20 and all(q.gap_min < q.gap_max and q.anchor == "pc" and q.entry_kind == "brk" for q in ps)
    assert len({(q.gap_min, q.gap_max, q.entry_m, q.stop_f, q.exit_min, q.fill_f) for q in ps}) == 20
    for q in ps:   # perturbed params still simulate and pass the reference check
        assert q.entry_m >= 2 and q.exit_min >= 30


# ------------------------------------------------------------------------------------------------
# v2: setups, filters, trade management (partial, breakeven, trailing), the gap-width stop
# ------------------------------------------------------------------------------------------------

EC10 = EC.model_copy(update={"starting_equity": 1e7})   # several contracts, so the p50 half-off leg exists


def test_v2_grid_size_and_params():
    from src.experiments.gf_grid import gf_grid_v2
    from src.strategies.gap_fade.config import GapFadeV2Config
    g = gf_grid_v2(("NQ",))
    assert len(g) == 6912 and len({ce.config_id for ce in g}) == 6912
    p = GFParams.from_config(GapFadeV2Config(symbol="NQ", setup="D", plan="p50", stop="gap1", filter="on_ext",
                                             exit="eod", gap_min=0.4))
    assert (p.anchor, p.gap_loc, p.entry_kind, p.entry_m, p.stop_kind, p.stop_f, p.fill_f, p.plan, p.filter_kind,
            p.exit_min, p.warmup, p.gap_max) == ("mid", "any", "conf", 15, "gap", 1.0, 1.0, "p50", "on_ext", None, 61,
                                                 math.inf)
    p = GFParams.from_config(GapFadeV2Config(symbol="NQ", setup="A", plan="trail"))
    assert (p.anchor, p.gap_loc, p.entry_kind, p.stop_kind, p.stop_f) == ("pc", "outside", "open", "ext", 0.0)
    assert math.isnan(p.fill_f) and p.is_v2


def _v2_sample(n: int, seed: int) -> list[GFParams]:
    from src.experiments.gf_grid import gf_grid_v2
    g = gf_grid_v2(("ES",))
    rng = np.random.default_rng(seed)
    # synthetic sample: lower the warm-up so ~70 sessions leave room to trade
    return [replace(GFParams.from_config(g[i].config), warmup=21, vol_len=20) for i in rng.choice(len(g), n, False)]


def test_v2_simulator_matches_reference_over_many_configs(data):
    kinds: Counter = Counter()
    plans: Counter = Counter()
    n_partial = n_traded = 0
    for p in _v2_sample(300, 4):
        sim = simulate_gf(data, p, exec_config=EC10, starting_equity=EC10.starting_equity)
        assert gf_integrity.check_sim_integrity(sim, data, EC10, p) == [], p
        kinds.update(sim.exit_reason.tolist())
        n_traded += len(sim.entry_idx) > 0
        plans[p.plan] += len(sim.entry_idx)
        n_partial += int((sim.part_ah >= 0).sum())
        # the blended exit reproduces the realized P&L
        if len(sim.entry_idx):
            r = sim.side * (sim.exit_px - sim.entry_px) * sim.quantity - 2 * sim.entry_commission
            assert np.allclose(r, sim.realized_pnl, atol=1e-6)
    assert n_traded > 150 and n_partial > 20
    assert set(kinds) >= {"target_exit", "time_exit", "stop_exit"}
    assert all(plans[k] > 0 for k in ("full", "half", "none", "p50", "be50", "trail"))


def test_v2_filters_split_the_setups(data):
    base = dict(warmup=21, vol_len=20, plan="full")
    side = {f: bt.setups(data, P(filter_kind=f, **base))["side"] for f in
            ("none", "no_mon", "with", "against", "on_ext", "on_in", "vol_hi", "vol_lo")}
    for a, b in (("with", "against"), ("on_ext", "on_in"), ("vol_hi", "vol_lo")):
        assert not ((side[a] != 0) & (side[b] != 0)).any()                  # the halves never overlap
        assert ((side[a] != 0) | (side[b] != 0)).sum() <= (side["none"] != 0).sum()
        assert (side[a] != 0).sum() > 0 and (side[b] != 0).sum() > 0
    wd = data.weekday
    assert ((side["no_mon"] != 0) == ((side["none"] != 0) & (wd != 0))).all()
    assert (side["none"][:21] == 0).all()


def test_v2_breakeven_and_trailing_move_the_stop(data):
    for plan in ("be50", "trail", "p50"):
        p = P(plan=plan, fill_f=1.0 if plan != "trail" else math.nan, warmup=21, vol_len=20, exit_min=None,
              stop_kind="atr", stop_f=0.5)
        sim = simulate_gf(data, p, exec_config=EC10, starting_equity=EC10.starting_equity)
        assert gf_integrity.check_sim_integrity(sim, data, EC10, p) == []
        stops = sim.exit_reason == "stop_exit"
        # some stop exits come after the stop moved: their fill is no worse than the entry minus slippage
        moved = stops & (sim.side * (sim.exit_px - sim.entry_base) > -3 * 0.25)
        assert moved.any(), plan


def test_v2_rty_ym_grids_and_reference():
    from src.experiments.gf_grid import gf_grid_v2_rty, gf_grid_v2_ym
    from src.strategies.gap_fade.config import GapFadeV2XConfig
    for fn in (gf_grid_v2_rty, gf_grid_v2_ym):
        g = fn(("RTY",))
        assert len(g) == 4608 and len({ce.config_id for ce in g}) == 4608
    p = GFParams.from_config(GapFadeV2XConfig(symbol="YM", entry="conf20", stop="gap1", plan="be50", gap_loc="outside",
                                              gap_min=0.05, exit="eod"))
    assert (p.entry_kind, p.entry_m, p.stop_kind, p.stop_f, p.plan, p.gap_loc, p.gap_min, p.exit_min, p.warmup) == \
        ("conf", 20, "gap", 1.0, "be50", "outside", 0.05, None, 61)


def test_v2_explicit_axes_match_reference(data):
    from src.experiments.gf_grid import gf_grid_v2_rty, gf_grid_v2_ym
    rng = np.random.default_rng(9)
    n_tr = 0
    for fn in (gf_grid_v2_rty, gf_grid_v2_ym):
        g = fn(("ES",))
        for i in rng.choice(len(g), 120, replace=False):
            p = replace(GFParams.from_config(g[i].config), warmup=21, vol_len=20)
            sim = simulate_gf(data, p, exec_config=EC10, starting_equity=EC10.starting_equity)
            assert gf_integrity.check_sim_integrity(sim, data, EC10, p) == [], p
            n_tr += len(sim.entry_idx)
    assert n_tr > 500


def test_v2_no_target_plans_keep_sessions_with_the_gap_already_filled(data):
    """none / trail trade every qualifying session; anchor plans skip a fill past the anchor (v1 semantics)."""
    base = dict(warmup=21, vol_len=20, entry_kind="conf", entry_m=15, exit_min=None)
    none = simulate_gf(data, P(plan="none", fill_f=math.nan, **base), exec_config=EC10, starting_equity=EC10.starting_equity)
    full = simulate_gf(data, P(plan="full", fill_f=1.0, **base), exec_config=EC10, starting_equity=EC10.starting_equity)
    st = bt.setups(data, P(plan="none", fill_f=math.nan, **base))
    past = [n for n in range(len(none.entry_idx))
            if not none.side[n] * (st["anchor"][int(none.session_idx[n])] - none.entry_base[n]) > 0]
    assert past, "expected some entries after the gap had filled"
    assert not set(int(none.session_idx[n]) for n in past) & set(full.session_idx.tolist())
