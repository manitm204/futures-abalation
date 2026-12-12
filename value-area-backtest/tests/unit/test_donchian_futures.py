"""Intraday Donchian futures breakout: grid, rules, integrity checks and look-ahead truncation."""

from __future__ import annotations

import copy
from dataclasses import replace
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import polars as pl
import pytest

from src.experiments.dn_grid import dn_grid_v1_5m, dn_grid_v1_15m
from src.experiments.dn_integrity import check_sim_integrity, truncation_invariance
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.experiments.funnel_robustness import local_perturbations_dn, perturbations_dn
from src.strategies.donchian_futures.backtest import DNData, DNParams, decisions, simulate_donchian
from src.strategies.donchian_futures.config import DonchianV1_15mConfig

ROOT = Path(__file__).resolve().parents[2]
CFG = ROOT / "configs" / "funnel" / "dn_funnel_es_v1_15m.yaml"


def _bars(n_sessions: int = 60, seed: int = 0) -> pl.DataFrame:
    """Synthetic ES-like 15-minute RTH bars (26 per session, 09:30-16:00 NY = 14:30-21:00 UTC in winter)."""
    rng = np.random.default_rng(seed)
    rows, px = [], 4000.0
    day = datetime(2019, 1, 7, tzinfo=timezone.utc)
    k = 0
    while k < n_sessions:
        if day.weekday() < 5:
            for b in range(26):
                ts = day.replace(hour=14, minute=30) + timedelta(minutes=15 * b)
                o = px + rng.normal(0, 1.0)
                c = o + rng.normal(0, 4.0)
                h, l = max(o, c) + abs(rng.normal(0, 2.0)), min(o, c) - abs(rng.normal(0, 2.0))
                rows.append({"bar_open_ts": ts, "session_date_ny": day.date(), "open": round(o * 4) / 4,
                             "high": round(h * 4) / 4 + 0.25, "low": round(l * 4) / 4 - 0.25,
                             "close": round(c * 4) / 4, "volume": float(rng.integers(500, 5000)),
                             "timeframe": "15min", "price_adjustment": 0.0})
                px = c
            k += 1
        day += timedelta(days=1)
    df = pl.DataFrame(rows).with_columns(pl.col("bar_open_ts").dt.cast_time_unit("us"))
    return df.with_columns(pl.col("bar_open_ts").dt.convert_time_zone("America/New_York").alias("bar_open_ts_ny"))


@pytest.fixture(scope="module")
def ec():
    return load_execution_config(load_funnel_config(CFG))


@pytest.fixture(scope="module")
def bars():
    return _bars()


def _p(**kw) -> DNParams:
    base = dict(symbol="ES", timeframe="15min", channel_lookback=10, exit_lookback=5, buffer_atr=0.0, stop_atr=1.5,
                target_r=2.0, direction="both", trend_filter="none", day_bias="none", entry_window="all",
                vol_mult=None, max_trades_day=0)
    return DNParams(**{**base, **kw})


def test_grid_sizes():
    g15, g5 = dn_grid_v1_15m(("ES",)), dn_grid_v1_5m(("ES",))
    assert len(g15) == len(g5) == 9216
    assert {c.config.channel_lookback for c in g5} == {20, 40, 80, 160}
    assert len({c.config_id for c in g15} | {c.config_id for c in g5}) == 18432


def test_exit_lookback_and_values():
    c = DonchianV1_15mConfig(symbol="ES", channel_lookback=40, exit_ratio="0.5", stop="mid", target_r="none")
    p = DNParams.from_config(c)
    assert (p.exit_lookback, p.stop_atr, p.target_r) == (20, None, None)


def test_first_close_only(bars):
    d = DNData(bars)
    up, dn = d.breakouts(10, 0.0)
    assert not (up[1:] & up[:-1]).any() and not (dn[1:] & dn[:-1]).any()
    with np.errstate(invalid="ignore"):
        beyond = d.close > d.upper(10)
    assert (up <= beyond).all()


@pytest.mark.parametrize("kw", [{}, {"direction": "long"}, {"stop_atr": None, "target_r": None},
                                {"exit_lookback": None, "max_trades_day": 1}, {"trend_filter": "ema200"},
                                {"day_bias": "with_day", "entry_window": "after_1000"}, {"vol_mult": 1.5},
                                {"buffer_atr": 0.25, "channel_lookback": 20, "exit_lookback": 20}])
def test_integrity_clean_and_no_lookahead(bars, ec, kw):
    p = _p(**kw)
    d = DNData(bars)
    sim = simulate_donchian(d, p, exec_config=ec, starting_equity=ec.starting_equity)
    assert check_sim_integrity(sim, d, ec, p) == []
    assert truncation_invariance(bars, p, exec_config=ec) == []
    assert (d.sess[sim.exit_idx] == d.sess[sim.entry_idx]).all()
    if p.direction == "long":
        assert (sim.side > 0).all()
    if p.max_trades_day == 1:
        assert len(np.unique(d.sess[sim.entry_idx])) == len(sim.entry_idx)


def test_filters_restrict_decisions(bars):
    d = DNData(bars)
    base = decisions(d, _p())
    late = decisions(d, _p(entry_window="after_1000"))
    assert late["ok"].sum() <= base["ok"].sum()
    k = late["k"][late["ok"]]
    assert (d.close_tod[k] >= 600).all()


def test_integrity_catches_tampering(bars, ec):
    p = _p()
    d = DNData(bars)
    sim = simulate_donchian(d, p, exec_config=ec, starting_equity=ec.starting_equity)
    assert len(sim.entry_idx) > 5
    t = copy.deepcopy(sim)
    t.stop_level[2] -= t.side[2] * 1.0
    assert "stop_not_per_rule" in check_sim_integrity(t, d, ec, p)
    t = copy.deepcopy(sim)
    t.entry_idx[2] = t.signal_idx[2]
    assert "entry_not_next_bar_same_session" in check_sim_integrity(t, d, ec, p)
    t = copy.deepcopy(sim)
    t.signal_idx[2] -= 1
    assert check_sim_integrity(t, d, ec, p)


def test_local_moves_and_perturbations(ec):
    lcfg = load_funnel_config(CFG).parameter_stability
    moves = local_perturbations_dn(_p(vol_mult=1.5), lcfg.local)
    labels = {m.split("=")[0] for m, _ in moves}
    assert labels == {"channel_lookback", "exit_lookback", "buffer_atr", "stop_atr", "target_r", "vol_mult"}
    assert all(p.buffer_atr >= 0 and (p.vol_mult or 1) >= 1 for _, p in moves)
    ps = perturbations_dn(_p(), config_id="x", base_seed=1, pcfg=lcfg.perturbation)
    assert len(ps) == lcfg.perturbation.n_per_config and all(p.channel_lookback != 10 for p in ps)
    assert replace(_p(), channel_lookback=12).channel_lookback == 12
