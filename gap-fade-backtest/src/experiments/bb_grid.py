"""Ablation grid for Bollinger Band trading (see src/strategies/bollinger/config.py).

v1: 10,368 configs per market (both bar sizes in one run): timeframe 2 x setup 4 x length 4 x mult 4 x
band 3 x filter 3 x exit 3 x stop 3. Every axis is used by every config, so there is nothing to collapse."""

from __future__ import annotations

from src.experiments.mr_grid import ConfigEntry, _grid, variants_per_symbol  # noqa: F401  (re-export)
from src.strategies.bollinger.config import (
    BANDS,
    EXITS,
    FILTERS,
    LENGTHS,
    MULTS,
    SETUPS,
    STOPS,
    TIMEFRAMES,
    BollingerV1Config,
)

AXES_BB_V1: dict[str, tuple] = {
    "timeframe": TIMEFRAMES, "setup": SETUPS, "length": LENGTHS, "mult": MULTS, "band": BANDS,
    "filter": FILTERS, "exit": EXITS, "stop": STOPS,
}


def bb_grid_v1(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_BB_V1, BollingerV1Config)


# v2 (breakouts + the feature screen's regime filters): 2 x 2 x 4 x 4 x 2 x 3 x 2 x 2 x 3 x 2 = 9,216 configs.
from src.strategies.bollinger.config import (  # noqa: E402
    ADX_V2, ATR_V2, BANDS_V2, MULTS_V2, SETUPS_V2, SLOPE_V2, STOPS_V2, BollingerV2Config,
)

AXES_BB_V2: dict[str, tuple] = {
    "timeframe": TIMEFRAMES, "setup": SETUPS_V2, "length": LENGTHS, "mult": MULTS_V2, "band": BANDS_V2,
    "adx": ADX_V2, "slope": SLOPE_V2, "atr": ATR_V2, "exit": EXITS, "stop": STOPS_V2,
}


def bb_grid_v2(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_BB_V2, BollingerV2Config)
