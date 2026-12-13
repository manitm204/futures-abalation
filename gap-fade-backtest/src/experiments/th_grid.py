"""Ablation grid for the Trendline Hedge (see src/strategies/trendline_hedge/config.py).

v1: 2,880 configs per market; v2: 960 (NQ, see config.py) (both bar sizes in one run). Settings a setup does not use are pinned by
the config class, so the full product collapses to unique backtests (`_grid` drops duplicate ids)."""

from __future__ import annotations

from src.experiments.mr_grid import ConfigEntry, _grid, variants_per_symbol  # noqa: F401  (re-export)
from src.strategies.trendline_hedge.config import (
    CE_MULTS,
    DN_EXITS,
    DN_LENGTHS,
    DN_TRENDS,
    LEGS,
    RSI_FILTERS,
    STOPS,
    TIMEFRAMES,
    TW_CUTOFFS,
    TW_DIRECTIONS,
    V2_CE_MULTS,
    V2_DN_LENGTHS,
    V2_SAT_PIVOTS,
    V2_STOPS,
    V2_TW_CUTOFFS,
    TrendlineHedgeV1Config,
    TrendlineHedgeV2Config,
)

AXES_TH_V1: dict[str, tuple] = {
    "timeframe": TIMEFRAMES, "legs": LEGS, "tw_direction": TW_DIRECTIONS, "rsi_filter": RSI_FILTERS,
    "ce_mult": CE_MULTS, "tw_cutoff": TW_CUTOFFS, "dn_length": DN_LENGTHS, "dn_trend": DN_TRENDS,
    "dn_exit": DN_EXITS, "stop": STOPS,
}


def th_grid_v1(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_TH_V1, TrendlineHedgeV1Config)


# v2 (NQ): v1 winners fixed, the flat-looking settings widened, pivot strength added -> 960 configs.
AXES_TH_V2: dict[str, tuple] = {
    "timeframe": ("5min",), "legs": ("both",), "tw_direction": ("both",), "rsi_filter": ("tl",),
    "ce_mult": V2_CE_MULTS, "tw_cutoff": V2_TW_CUTOFFS, "dn_length": V2_DN_LENGTHS, "dn_trend": ("on",),
    "dn_exit": ("mid",), "stop": V2_STOPS, "sat_pivot": V2_SAT_PIVOTS,
}


def th_grid_v2(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_TH_V2, TrendlineHedgeV2Config)
