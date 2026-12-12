"""Typed config + ablation axes for Linreg & Trendlines (ParkF's "[_ParkF]Linreg & Trendlines" indicator
turned into a long-only intraday strategy, specified by the user 2026-12-02).

Baseline (the user's brief): 5-minute bars, long only.
  entries : (a) the close breaks above the upper band of the 100-bar linear regression channel
                (2 standard deviations; the script draws 1, 2 and 3), or
            (b) the close breaks above one of the script's falling swing trendlines (primary: pivots
                of 25 bars, secondary: 10 bars);
  filters : the decision bar closes above the session VWAP (CME session from 18:00 NY, as TradingView's
            default "Session" anchor), and the last closed 15m bar's Donchian trendline signal
            (zard96, length 60) is bullish (its last event was a long entry, not an exit);
  exit    : the close falls below the Chandelier long stop (highest close of 22 bars - 3 x ATR(22),
            everget), filled at the next bar's open; or the session's last close.
  Shared with the other futures families: decisions at a bar close, fills at the next bar's open,
  day-session trading only, entries from the open until 30 minutes before the close, flat at the close,
  an optional ATR(14) stop (stop axis) live inside each bar.

Indicators run on ALL-HOURS bars (CME Globex, anchored at 18:00 NY, as TradingView draws them).

Axes (v1, 2,808 configs per market after collapsing settings a setup does not use):
  timeframe   : 5min, 15min                 entry bars (baseline 5min)
  setups      : both, linreg, trendline     which entries trade
  lr_length   : 50, 100, 200                regression window (bars)
  lr_band     : 1.0, 2.0, 3.0               upper band broken, in standard deviations
  tl_set      : both, primary, secondary    which trendlines count
  vwap_filter : on, off
  dn_filter   : on, off                     15m Donchian-trendline signal bullish
  ce_mult     : 2.0, 3.0, 4.0               Chandelier ATR multiple
  stop        : none, 1.5, 3.0              x ATR(14) of the entry bars
With setups = linreg the trendline axis is pinned, with setups = trendline the regression axes are:
  both 2x3x3x3x2x2x3x3 = 1,944; linreg 2x3x3x2x2x3x3 = 648; trendline 2x3x2x2x3x3 = 216.
"""

from __future__ import annotations

from typing import Literal

from pydantic import model_validator

from src.utils.config_models import FrozenModel

ATR_STOP_PERIOD = 14
LAST_ENTRY_MINUTES = 30     # fills stop this many minutes before the session close

TIMEFRAMES: tuple[str, ...] = ("5min", "15min")
SETUPS: tuple[str, ...] = ("both", "linreg", "trendline")
LR_LENGTHS: tuple[int, ...] = (50, 100, 200)
LR_BANDS: tuple[float, ...] = (1.0, 2.0, 3.0)
TL_SETS: tuple[str, ...] = ("both", "primary", "secondary")
VWAP_FILTERS: tuple[str, ...] = ("on", "off")
DN_FILTERS: tuple[str, ...] = ("on", "off")
CE_MULTS: tuple[float, ...] = (2.0, 3.0, 4.0)
STOPS: tuple[str, ...] = ("none", "1.5", "3.0")

LR_AXES = ("lr_length", "lr_band")
TL_AXES = ("tl_set",)


class LinregTrendlinesV1Config(FrozenModel):
    symbol: str
    timeframe: Literal["5min", "15min"] = "5min"
    setups: Literal["both", "linreg", "trendline"] = "both"
    lr_length: Literal[50, 100, 200] = 100
    lr_band: Literal[1.0, 2.0, 3.0] = 2.0
    tl_set: Literal["both", "primary", "secondary"] = "both"
    vwap_filter: Literal["on", "off"] = "on"
    dn_filter: Literal["on", "off"] = "on"
    ce_mult: Literal[2.0, 3.0, 4.0] = 3.0
    stop: Literal["none", "1.5", "3.0"] = "none"

    @model_validator(mode="before")
    @classmethod
    def _pin_unused(cls, v):
        """An entry that does not trade has its axes pinned to the defaults (one config, not many)."""
        if isinstance(v, dict):
            v = dict(v)
            pin = TL_AXES if v.get("setups") == "linreg" else LR_AXES if v.get("setups") == "trendline" else ()
            for k in pin:
                v[k] = cls.model_fields[k].default
        return v

    @property
    def stop_atr_value(self) -> float | None:
        return None if self.stop == "none" else float(self.stop)
