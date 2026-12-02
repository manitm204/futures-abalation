"""Ablation grid for the futures moving-average crossover (see src/strategies/ma_futures/config.py).

v1: 5,184 configs per market (both bar sizes in one run)."""

from __future__ import annotations

from src.experiments.mr_grid import ConfigEntry, _grid, variants_per_symbol  # noqa: F401  (re-export)
from src.strategies.ma_futures.config import (
    ADX_FILTERS,
    DIRECTIONS,
    FAST_LENGTHS,
    HOLDS,
    MA_TYPES,
    SLOW_LENGTHS,
    STOPS,
    TIMEFRAMES,
    MAFuturesV1Config,
    MAFuturesV2Config,
    TIMEFRAMES_V2, FAST_LENGTHS_V2, SLOW_LENGTHS_V2, DIRECTIONS_V2, FILTERS_V2,
)

AXES_MA_V1: dict[str, tuple] = {
    "timeframe": TIMEFRAMES, "ma_type": MA_TYPES, "fast_length": FAST_LENGTHS, "slow_length": SLOW_LENGTHS,
    "direction": DIRECTIONS, "hold": HOLDS, "stop": STOPS, "adx_filter": ADX_FILTERS,
}


def ma_grid_v1(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_MA_V1, MAFuturesV1Config)


# v2 (GC / CL / 6E): 2,916 configs per market, all three bar sizes in one run.
AXES_MA_V2: dict[str, tuple] = {
    "timeframe": TIMEFRAMES_V2, "ma_type": MA_TYPES, "fast_length": FAST_LENGTHS_V2,
    "slow_length": SLOW_LENGTHS_V2, "direction": DIRECTIONS_V2, "hold": HOLDS, "stop": STOPS, "filter": FILTERS_V2,
}


def ma_grid_v2(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_MA_V2, MAFuturesV2Config)
