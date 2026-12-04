"""Ablation grid for Linreg & Trendlines (see src/strategies/linreg_trendlines/config.py).

v1: 2,808 configs per market (both bar sizes in one run). Settings an entry does not use are pinned by
the config class, so the full product collapses to unique backtests (`_grid` drops duplicate ids)."""

from __future__ import annotations

from src.experiments.mr_grid import ConfigEntry, _grid, variants_per_symbol  # noqa: F401  (re-export)
from src.strategies.linreg_trendlines.config import (
    CE_MULTS,
    DN_FILTERS,
    LR_BANDS,
    LR_LENGTHS,
    SETUPS,
    STOPS,
    TIMEFRAMES,
    TL_SETS,
    VWAP_FILTERS,
    LinregTrendlinesV1Config,
)

AXES_LT_V1: dict[str, tuple] = {
    "timeframe": TIMEFRAMES, "setups": SETUPS, "lr_length": LR_LENGTHS, "lr_band": LR_BANDS, "tl_set": TL_SETS,
    "vwap_filter": VWAP_FILTERS, "dn_filter": DN_FILTERS, "ce_mult": CE_MULTS, "stop": STOPS,
}


def lt_grid_v1(symbols: tuple[str, ...]) -> list[ConfigEntry]:
    return _grid(symbols, AXES_LT_V1, LinregTrendlinesV1Config)
