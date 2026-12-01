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
)

AXES_MA_V1: dict[str, tuple] = {
    "timeframe": TIMEFRAMES, "ma_type": MA_TYPES, "fast_length": FAST_LENGTHS, "slow_length": SLOW_LENGTHS,
    "direction": DIRECTIONS, "hold": HOLDS, "stop": STOPS, "adx_filter": ADX_FILTERS,
}


def ma_grid_v1(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_MA_V1, MAFuturesV1Config)
