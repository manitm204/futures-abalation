"""Ablation grids for the value-area "80% rule" (see src/strategies/value_area/config.py).

v1: 5,184 configs per market: profile 3 x va 2 x accept 4 x window 2 x open_loc 3 x prior_close 2 x target 3 x
stop 3 x invalidate 2 on 1-minute bars.
v2 index (ES / NQ / YM): 15,552 configs: profile 3 x va 4 x accept 4 x window 2 x side 3 x target 3 x stop 3 x
invalidate 2 x open_dist 3.
v2 RTY: 5,184 configs: profile 3 x va 4 x accept 4 x window 2 x side 3 x target 3 x stop 2 x invalidate 1 x
open_dist 3.
v3 (ZN / 6E): 864 configs: profile 3 x va 2 x accept 3 (15m / 30m / 60m) x window 2 x side 3 x target 2 (far / close)
x stop 2 (ext / va0.5) x invalidate off x open_dist 2 (any / far). Every axis is used by every config, so there is nothing to collapse."""

from __future__ import annotations

from src.experiments.mr_grid import ConfigEntry, _grid, variants_per_symbol  # noqa: F401  (re-export)
from src.strategies.value_area.config import (
    ACCEPTS,
    INVALIDATES,
    OPEN_LOCS,
    PRIOR_CLOSES,
    PROFILES,
    STOPS,
    TARGETS,
    TIMEFRAMES,
    V2_ACCEPTS,
    V2_OPEN_DISTS,
    V2_RTY_ACCEPTS,
    V2_RTY_INVALIDATES,
    V2_RTY_STOPS,
    V2_SIDES,
    V2_STOPS,
    V2_TARGETS,
    V2_VAS,
    V3_ACCEPTS,
    V3_INVALIDATES,
    V3_OPEN_DISTS,
    V3_STOPS,
    V3_TARGETS,
    V3_VAS,
    VAS,
    WINDOWS,
    ValueAreaV1Config,
    ValueAreaV2Config,
)

AXES_VA_V1: dict[str, tuple] = {
    "timeframe": TIMEFRAMES, "profile": PROFILES, "va": VAS, "accept": ACCEPTS, "window": WINDOWS,
    "open_loc": OPEN_LOCS, "prior_close": PRIOR_CLOSES, "target": TARGETS, "stop": STOPS, "invalidate": INVALIDATES,
}
AXES_VA_V2: dict[str, tuple] = {
    "timeframe": TIMEFRAMES, "profile": PROFILES, "va": V2_VAS, "accept": V2_ACCEPTS, "window": WINDOWS,
    "side": V2_SIDES, "target": V2_TARGETS, "stop": V2_STOPS, "invalidate": INVALIDATES, "open_dist": V2_OPEN_DISTS,
}
AXES_VA_V2_RTY: dict[str, tuple] = {
    **AXES_VA_V2, "accept": V2_RTY_ACCEPTS, "stop": V2_RTY_STOPS, "invalidate": V2_RTY_INVALIDATES,
}

AXES_VA_V3: dict[str, tuple] = {
    **AXES_VA_V2, "va": V3_VAS, "accept": V3_ACCEPTS, "target": V3_TARGETS, "stop": V3_STOPS,
    "invalidate": V3_INVALIDATES, "open_dist": V3_OPEN_DISTS,
}


def va_grid_v1(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_VA_V1, ValueAreaV1Config)


def va_grid_v2(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_VA_V2, ValueAreaV2Config)


def va_grid_v2_rty(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_VA_V2_RTY, ValueAreaV2Config)


def va_grid_v3(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_VA_V3, ValueAreaV2Config)
