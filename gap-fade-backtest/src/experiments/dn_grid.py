"""Ablation grids for the intraday Donchian futures breakout (see src/strategies/donchian_futures/config.py).

v1: one grid per bar size, 9,216 configs each (18,432 per market)."""

from __future__ import annotations

from src.experiments.mr_grid import ConfigEntry, _grid, variants_per_symbol  # noqa: F401  (re-export)
from src.strategies.donchian_futures.config import (
    BUFFER_ATRS,
    DAY_BIASES,
    DIRECTIONS,
    ENTRY_WINDOWS,
    EXIT_RATIOS,
    LOOKBACKS_5M,
    LOOKBACKS_15M,
    MAX_TRADES_DAY,
    STOPS,
    TARGETS,
    TREND_FILTERS,
    VOL_FILTERS,
    DonchianV1_5mConfig,
    DonchianV1_15mConfig,
    DonchianV2_15mConfig,
    ENTRY_WINDOWS_V2,
)

AXES_DN_V1_15M: dict[str, tuple] = {
    "timeframe": ("15min",), "channel_lookback": LOOKBACKS_15M, "exit_ratio": EXIT_RATIOS,
    "buffer_atr": BUFFER_ATRS, "stop": STOPS, "target_r": TARGETS, "direction": DIRECTIONS,
    "trend_filter": TREND_FILTERS, "day_bias": DAY_BIASES, "entry_window": ENTRY_WINDOWS,
    "vol_filter": VOL_FILTERS, "max_trades_day": MAX_TRADES_DAY,
}
AXES_DN_V1_5M: dict[str, tuple] = {**AXES_DN_V1_15M, "timeframe": ("5min",), "channel_lookback": LOOKBACKS_5M}


def dn_grid_v1_15m(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_DN_V1_15M, DonchianV1_15mConfig)


def dn_grid_v1_5m(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_DN_V1_5M, DonchianV1_5mConfig)


AXES_DN_V2_15M: dict[str, tuple] = {**AXES_DN_V1_15M, "entry_window": ENTRY_WINDOWS_V2, "max_trades_day": (0,)}


def dn_grid_v2_15m(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    """v2 15m, 4,608 configs per market (RTY, YM, GC, CL, 6E)."""
    return _grid(symbols, AXES_DN_V2_15M, DonchianV2_15mConfig)
