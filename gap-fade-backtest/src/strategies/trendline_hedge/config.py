"""Typed config + ablation axes for the Trendline Hedge (a two-setup trendline strategy from a video).

Two setups share one account and one position at a time:

  Two-Way Trendline (long or short)
    entry   : a "Crossed & Closed" alert of Simple Auto Trend Lines (ire0n, pivot strength 5, a line is
              invalidated after 3 consecutive bars beyond it, at most 2 lines per side): a close
              through a falling resistance line goes long, through a rising support line goes short;
    filters : the last closed 1h RSI-with-trendlines signal (OskarGallard, RSI 14, pivot period 10)
              agrees, and the Chandelier Exit (everget, ATR 22, lookback 22) direction agrees;
    window  : fills from the day-session open to open + tw_cutoff minutes (video, NQ: 09:30-11:30);
    exit    : the Chandelier flips against the trade (next open), or the session's last close.
  Donchian Trendline (long only)
    entry   : the close crosses the falling upper line of zard96's Donchian trendlines (length N,
              slope 0.03 x ATR(14));
    filters : last closed 15m EMA(38) > EMA(62) (dn_trend = on), and the decision bar closes above
              the EMA(200) of the entry bars;
    window  : fills from the session open until 30 minutes before the session close (NQ: 15:30);
    exit    : the close crosses under the midpoint or the rising lower line (dn_exit = orig) or under
              the midpoint only (dn_exit = mid), at the next open; or the session's last close.
  Shared: decisions at a bar close, filled at the next bar's open; the Donchian setup wins a
  same-bar tie while flat; an optional ATR(14) stop (stop axis) is live intrabar for both setups.

Indicators run on ALL-HOURS bars (CME Globex, anchored at 18:00 NY, as TradingView draws them),
because the video's indicators were read off such a chart. Trading is day-session only (each root's
`is_regular_session` window, src/data/futures.py SESSIONS), flat at the session's last close, like
every other futures family here.

Axes (v1, 2,880 configs per market after collapsing settings a setup does not use):
  timeframe    : 5min, 15min                        entry bars (the video: 5min)
  legs         : both, twoway, donchian             which setups trade
  tw_direction : both, long                         Two-Way sides
  rsi_filter   : tl, off                            1h RSI-trendline filter on Two-Way entries
  ce_mult      : 2.0, 3.0, 4.0                      Chandelier ATR multiple (gate + Two-Way exit)
  tw_cutoff    : 60, 120, 180                       Two-Way entry window, minutes after the open
  dn_length    : 40, 60, 80                         Donchian trendline length (bars)
  dn_trend     : on, off                            15m EMA(38) > EMA(62) filter
  dn_exit      : orig, mid                          Donchian exit lines
  stop         : none, 1.5, 2.5                     x ATR(14) of the entry bars, both setups
With legs = twoway the Donchian axes are pinned to their defaults, with legs = donchian the Two-Way
axes are, so the grid holds no duplicate backtests:
  both 2x2x2x3x3x3x2x2x3 = 2,592; twoway 2x2x2x3x3x3 = 216; donchian 2x3x2x2x3 = 72.
"""

from __future__ import annotations

from typing import Literal

from pydantic import model_validator

from src.utils.config_models import FrozenModel

ATR_STOP_PERIOD = 14
DN_LAST_ENTRY_MINUTES = 30     # Donchian fills stop this many minutes before the session close

TIMEFRAMES: tuple[str, ...] = ("5min", "15min")
LEGS: tuple[str, ...] = ("both", "twoway", "donchian")
TW_DIRECTIONS: tuple[str, ...] = ("both", "long")
RSI_FILTERS: tuple[str, ...] = ("tl", "off")
CE_MULTS: tuple[float, ...] = (2.0, 3.0, 4.0)
TW_CUTOFFS: tuple[int, ...] = (60, 120, 180)
DN_LENGTHS: tuple[int, ...] = (40, 60, 80)
DN_TRENDS: tuple[str, ...] = ("on", "off")
DN_EXITS: tuple[str, ...] = ("orig", "mid")
STOPS: tuple[str, ...] = ("none", "1.5", "2.5")

TW_AXES = ("tw_direction", "rsi_filter", "ce_mult", "tw_cutoff")
DN_AXES = ("dn_length", "dn_trend", "dn_exit")


class TrendlineHedgeV1Config(FrozenModel):
    symbol: str
    timeframe: Literal["5min", "15min"] = "5min"
    legs: Literal["both", "twoway", "donchian"] = "both"
    tw_direction: Literal["both", "long"] = "both"
    rsi_filter: Literal["tl", "off"] = "tl"
    ce_mult: Literal[2.0, 3.0, 4.0] = 3.0
    tw_cutoff: Literal[60, 120, 180] = 120
    dn_length: Literal[40, 60, 80] = 60
    dn_trend: Literal["on", "off"] = "on"
    dn_exit: Literal["orig", "mid"] = "orig"
    stop: Literal["none", "1.5", "2.5"] = "none"

    @model_validator(mode="before")
    @classmethod
    def _pin_unused(cls, v):
        """A setup that does not trade has its axes pinned to the defaults (one config, not many)."""
        if isinstance(v, dict):
            v = dict(v)
            pin = TW_AXES if v.get("legs") == "donchian" else DN_AXES if v.get("legs") == "twoway" else ()
            for k in pin:
                v[k] = cls.model_fields[k].default
        return v

    @property
    def stop_atr_value(self) -> float | None:
        return None if self.stop == "none" else float(self.stop)


# ---------------------------------------------------------------------------------------------------
# v2 (NQ, specified 2026-12-02 after reading NQ v1): the v1 winners are fixed -- 5min bars, both setups,
# Two-Way long + short, the RSI-trendline filter on, the 15m EMA trend filter on, the midpoint-only
# Donchian exit -- and the settings that looked flat in v1 are widened, plus the trendline pivot
# strength (a fixed video setting in v1) becomes an axis:
#   dn_length 5 / 20 / 50 / 80 / 150      tw_cutoff 30 / 60 / 120 / 360 (360 = all day on NQ)
#   ce_mult   1 / 2 / 3 / 5               stop none / 0.75 / 1.5 / 3 x ATR(14)
#   sat_pivot 3 / 5 / 10
# 5 x 4 x 4 x 4 x 3 = 960 configs.
V2_DN_LENGTHS: tuple[int, ...] = (5, 20, 50, 80, 150)
V2_TW_CUTOFFS: tuple[int, ...] = (30, 60, 120, 360)
V2_CE_MULTS: tuple[float, ...] = (1.0, 2.0, 3.0, 5.0)
V2_STOPS: tuple[str, ...] = ("none", "0.75", "1.5", "3.0")
V2_SAT_PIVOTS: tuple[int, ...] = (3, 5, 10)


class TrendlineHedgeV2Config(FrozenModel):
    symbol: str
    timeframe: Literal["5min"] = "5min"
    legs: Literal["both"] = "both"
    tw_direction: Literal["both"] = "both"
    rsi_filter: Literal["tl"] = "tl"
    ce_mult: Literal[1.0, 2.0, 3.0, 5.0] = 3.0
    tw_cutoff: Literal[30, 60, 120, 360] = 120
    dn_length: Literal[5, 20, 50, 80, 150] = 80
    dn_trend: Literal["on"] = "on"
    dn_exit: Literal["mid"] = "mid"
    stop: Literal["none", "0.75", "1.5", "3.0"] = "1.5"
    sat_pivot: Literal[3, 5, 10] = 5

    @property
    def stop_atr_value(self) -> float | None:
        return None if self.stop == "none" else float(self.stop)
