"""Ablation grid for fading the opening gap (see src/strategies/gap_fade/config.py).

v1: 11,664 configs per market: anchor 2 (prior close / range-midpoint control) x gap_min 3 x gap_max 2 x gap_loc 3 x
entry 4 x target 3 x stop 3 x exit 3 x side 3 on 1-minute bars. Every axis is used by every config, so there is
nothing to collapse.
v2 (NQ): 6,912 configs: setup 4 (the v1 NQ validation clusters) x gap_min 3 x side 3 x filter 8 x plan 6 x stop 2 x
exit 2."""

from __future__ import annotations

from src.experiments.mr_grid import ConfigEntry, _grid, variants_per_symbol  # noqa: F401  (re-export)
from src.strategies.gap_fade.config import (
    ANCHORS,
    ENTRIES,
    EXITS,
    GAP_LOCS,
    GAP_MAXS,
    GAP_MINS,
    SIDES,
    STOPS,
    TARGETS,
    TIMEFRAMES,
    V2_EXITS,
    V2_FILTERS,
    V2_GAP_MINS,
    V2_PLANS,
    V2_SETUP_KEYS,
    V2_STOPS,
    RTY2_AXES,
    YM2_AXES,
    GapFadeV1Config,
    GapFadeV2Config,
    GapFadeV2XConfig,
)

AXES_GF_V1: dict[str, tuple] = {
    "timeframe": TIMEFRAMES, "anchor": ANCHORS, "gap_min": GAP_MINS, "gap_max": GAP_MAXS, "gap_loc": GAP_LOCS,
    "entry": ENTRIES, "target": TARGETS, "stop": STOPS, "exit": EXITS, "side": SIDES,
}


def gf_grid_v1(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_GF_V1, GapFadeV1Config)


AXES_GF_V2: dict[str, tuple] = {
    "timeframe": TIMEFRAMES, "setup": V2_SETUP_KEYS, "gap_min": V2_GAP_MINS, "side": SIDES, "filter": V2_FILTERS,
    "plan": V2_PLANS, "stop": V2_STOPS, "exit": V2_EXITS,
}


def gf_grid_v2(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_GF_V2, GapFadeV2Config)


AXES_GF_V2_RTY: dict[str, tuple] = {"timeframe": TIMEFRAMES, **RTY2_AXES}
AXES_GF_V2_YM: dict[str, tuple] = {"timeframe": TIMEFRAMES, **YM2_AXES}


def gf_grid_v2_rty(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_GF_V2_RTY, GapFadeV2XConfig)


def gf_grid_v2_ym(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_GF_V2_YM, GapFadeV2XConfig)
