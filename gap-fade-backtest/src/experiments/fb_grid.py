"""Ablation grid for the Fibonacci retracement pullback (see src/strategies/fibonacci/config.py).

v1: 5,184 configs per market (both bar sizes in one run): timeframe 2 x anchor 4 x level 9 x trigger 2 x
trend 3 x stop 3 x target 4. Every axis is used by every config, so there is nothing to collapse."""

from __future__ import annotations

from src.experiments.mr_grid import ConfigEntry, _grid, variants_per_symbol  # noqa: F401  (re-export)
from src.strategies.fibonacci.config import (
    ANCHORS,
    LEVELS,
    STOPS,
    TARGETS,
    TIMEFRAMES,
    TRENDS,
    TRIGGERS,
    FibonacciV1Config,
)

AXES_FB_V1: dict[str, tuple] = {
    "timeframe": TIMEFRAMES, "anchor": ANCHORS, "level": LEVELS, "trigger": TRIGGERS, "trend": TRENDS,
    "stop": STOPS, "target": TARGETS,
}


def fb_grid_v1(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_FB_V1, FibonacciV1Config)


# v2 (RTY, 15m only): 7 x 8 x 2 x 3 x 5 x 5 = 8,400 configs (see config.py).
from src.strategies.fibonacci.config import (  # noqa: E402
    ANCHORS_V2,
    LEVELS_V2,
    STOPS_V2,
    TARGETS_V2,
    FibonacciV2Config,
)

AXES_FB_V2: dict[str, tuple] = {
    "timeframe": ("15min",), "anchor": ANCHORS_V2, "level": LEVELS_V2, "trigger": TRIGGERS, "trend": TRENDS,
    "stop": STOPS_V2, "target": TARGETS_V2,
}


def fb_grid_v2(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_FB_V2, FibonacciV2Config)


# v3 (ES / NQ / YM / GC transfer, 15m, close trigger): 5 x 8 x 3 x 4 x 4 = 1,920 configs.
from src.strategies.fibonacci.config import ANCHORS_V3, STOPS_V3, TARGETS_V3, FibonacciV3Config  # noqa: E402

AXES_FB_V3: dict[str, tuple] = {
    "timeframe": ("15min",), "anchor": ANCHORS_V3, "level": LEVELS_V2, "trigger": ("close",), "trend": TRENDS,
    "stop": STOPS_V3, "target": TARGETS_V3,
}


def fb_grid_v3(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_FB_V3, FibonacciV3Config)
