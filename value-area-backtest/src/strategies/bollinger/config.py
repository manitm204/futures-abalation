"""Typed config + ablation axes for Bollinger Band trading on futures (v1).

Built 2026-12-04 from the research report reports/Bollinger Band trading strategies.md. One engine runs
the bands both ways -- FADE them (mean reversion, the report's family 1) and FOLLOW them (breakout / trend,
Bollinger's Method IV and the band-breakout systems) -- so the grid itself answers "which side of the band
pays?". A band-type axis runs Bollinger's standard-deviation bands next to two width-matched CONTROL bands
through identical code, so the grid also answers "does the standard-deviation scaling matter?" (the report's
fixed-envelope / Keltner controls; Leung & Chong found plain envelopes beat Bollinger Bands).

Bands (every indicator runs on DAY-SESSION bars only, rolling across sessions; overnight bars are ignored --
the report's "RTH-only bands", Bollinger's own data-sufficiency rule for thin bars):
  mid      = SMA(length) of the close
  sd       : mid +/- mult x SD(length)                     (population SD, ddof = 0, as Bollinger specifies)
  atr      : mid +/- mult x ATR(length) x c_atr            (Keltner-style; c_atr = median of SD/ATR over the
                                                            last CAL_BARS bars, so the median width matches sd)
  pct      : mid +/- mult x mid x c_pct                    (fixed-percentage envelope; c_pct = median of SD/mid
                                                            over the last CAL_BARS bars -- the width follows
                                                            only the slow median, not the current volatility)
  A bar has bands only once the CAL_BARS medians exist, for every band type, so all three trade the same span.

Setups (long shown; shorts mirror every rule; one signal per event, not per bar):
  fade_close   : the close is below the lower band, the bar before's was not -> long (buy the stretch)
  fade_reentry : the bar before closed below the lower band, this bar closes back at/above it -> long
  break_close  : the close is above the upper band, the bar before's was not -> long (follow the break)
  break_close2 : the 2nd close in a row above the upper band (Bollinger Method IV) -> long
Filter (judged at the decision close):
  none
  ema200 : longs only above EMA(200), shorts only below (higher-timeframe trend gate)
  adx    : fades only when ADX(14) < ADX_FADE_MAX, breakouts only when ADX(14) > ADX_BREAK_MIN
           (Method IV's regime switch, applied to the setup the config trades)
Exit (close-based, decided at a bar's close, filled at the next bar's open):
  mid      : fade -> the close reaches the middle band;      breakout -> the close falls back through it
  opposite : fade -> the close reaches the opposite band;    breakout -> the close crosses the opposite band
  eod      : no band exit, hold to the session close (stop only)
Stop: entry -/+ k (1.5 / 2 / 3) x ATR(14) of the decision bar, live inside every bar from the fill bar.

Shared with the other futures families: decisions at a bar's close fill at the next bar's open; day-session
trading only; entries from the session open until 30 minutes before the close; flat at the session close;
unlevered whole contracts, $2.50 per contract per side and 1 tick of slippage per side.

Axes (v1, 10,368 configs per market):
  timeframe 2 x setup 4 x length 4 x mult 4 x band 3 x filter 3 x exit 3 x stop 3.
(2026-12-04, before any run: the user widened the first 5,184-config draft to ~10k and swapped the 1h bars
for 30m; band length 30 and a 2-ATR stop were added.)
"""

from __future__ import annotations

from typing import Literal

from src.utils.config_models import FrozenModel

ATR_PERIOD = 14             # stop distance
ADX_PERIOD = 14
ADX_FADE_MAX = 20.0         # adx filter: fades only below this
ADX_BREAK_MIN = 25.0        # adx filter: breakouts only above this
EMA_LENGTH = 200
CAL_BARS = 500              # width-matching window of the control bands (day-session bars)
LAST_ENTRY_MINUTES = 30     # entries stop this many minutes before the session close

TIMEFRAMES: tuple[str, ...] = ("15min", "30min")
SETUPS: tuple[str, ...] = ("fade_close", "fade_reentry", "break_close", "break_close2")
LENGTHS: tuple[int, ...] = (10, 20, 30, 50)
MULTS: tuple[float, ...] = (1.0, 1.5, 2.0, 2.5)
BANDS: tuple[str, ...] = ("sd", "atr", "pct")
CONTROL_BANDS: tuple[str, ...] = ("atr", "pct")
FILTERS: tuple[str, ...] = ("none", "ema200", "adx")
EXITS: tuple[str, ...] = ("mid", "opposite", "eod")
STOPS: tuple[str, ...] = ("atr1.5", "atr2.0", "atr3.0")


class BollingerV1Config(FrozenModel):
    symbol: str
    timeframe: Literal["15min", "30min"] = "15min"
    setup: Literal["fade_close", "fade_reentry", "break_close", "break_close2"] = "fade_close"
    length: Literal[10, 20, 30, 50] = 20
    mult: Literal[1.0, 1.5, 2.0, 2.5] = 2.0
    band: Literal["sd", "atr", "pct"] = "sd"
    filter: Literal["none", "ema200", "adx"] = "none"
    exit: Literal["mid", "opposite", "eod"] = "mid"
    stop: Literal["atr1.5", "atr2.0", "atr3.0"] = "atr3.0"

    @property
    def is_control(self) -> bool:
        return self.band in CONTROL_BANDS


def split_setup(setup: str) -> tuple[str, str]:
    """'fade_close' -> ('fade', 'close'); 'break_close2' -> ('break', 'close2');
    'trend_pullback' -> ('trend', 'pullback')."""
    mode, trig = setup.split("_", 1)
    ok = {"fade": ("close", "reentry"), "break": ("close", "close2"), "trend": ("pullback",)}
    if trig not in ok.get(mode, ()):
        raise ValueError(f"Unknown setup {setup!r}")
    return mode, trig


# ------------------------------------------------------------------------------------------------
# trend_pullback (added 2026-12-04 for the feature screen; Bollinger's Method II "buy the pullback in a
# band walk"): long when a bar's low reaches the middle band and it closes back above it, at the FIRST
# such bar after a close above the upper band within the last `length` bars. Shorts mirror it. Trades in
# the walk's direction, so its exits and ADX rule are the breakout's (exit when the close falls back
# through the middle / opposite band; ADX filter = trade only when ADX(14) > ADX_BREAK_MIN).
# ------------------------------------------------------------------------------------------------
SETUPS_SCREEN: tuple[str, ...] = (*SETUPS, "trend_pullback")


class BollingerScreenConfig(FrozenModel):
    """The feature screen's base universe: the v1 axes with no filter, plus the trend pullback."""
    symbol: str
    timeframe: Literal["15min", "30min"] = "15min"
    setup: Literal["fade_close", "fade_reentry", "break_close", "break_close2", "trend_pullback"] = "fade_close"
    length: Literal[10, 20, 30, 50] = 20
    mult: Literal[1.0, 1.5, 2.0, 2.5] = 2.0
    band: Literal["sd", "atr", "pct"] = "sd"
    filter: Literal["none"] = "none"
    exit: Literal["mid", "opposite", "eod"] = "mid"
    stop: Literal["atr1.5", "atr2.0", "atr3.0"] = "atr3.0"


def split_stop(stop: str) -> float:
    """'atr1.5' -> 1.5 (ATR(14) multiples from the entry)."""
    if not stop.startswith("atr"):
        raise ValueError(f"Unknown stop {stop!r}")
    return float(stop[3:])


# ------------------------------------------------------------------------------------------------
# v2 (2026-12-04): breakouts only, shaped by the feature screen (runs/feature_screen/bb_screen_v1, development
# 2018-2022 of ES / NQ / RTY / YM): ADX(14) < 20 was the strongest breakout filter on all four markets, a flat
# middle band and a high ATR regime also helped; fades stayed near PF 1 after any filter. The three regime
# filters are on/off axes next to "none" (the control); the Keltner (atr) control band is dropped, the fixed-%
# envelope stays; widths shift down (v1 RTY survivors sat at 1.0, none at 2.5).
#   timeframe 2 x setup 2 x length 4 x mult 4 x band 2 x adx 3 x slope 2 x atr 2 x exit 3 x stop 2 = 9,216.
# ------------------------------------------------------------------------------------------------
SLOPE_FLAT_MAX = 0.05       # |middle-band slope| in ATR(14) per bar (5-bar slope), the screen's "slope_flat"
ATR_HIGH_PCT = 2 / 3        # ATR(14) percentile among the last 500 day-session bars, the screen's "atr_high"
SETUPS_V2: tuple[str, ...] = ("break_close", "break_close2")
MULTS_V2: tuple[float, ...] = (0.75, 1.0, 1.5, 2.0)
BANDS_V2: tuple[str, ...] = ("sd", "pct")
ADX_V2: tuple[str, ...] = ("none", "lt25", "lt20")
SLOPE_V2: tuple[str, ...] = ("none", "flat")
ATR_V2: tuple[str, ...] = ("none", "high")
STOPS_V2: tuple[str, ...] = ("atr1.5", "atr2.5")


class BollingerV2Config(FrozenModel):
    symbol: str
    timeframe: Literal["15min", "30min"] = "15min"
    setup: Literal["break_close", "break_close2"] = "break_close"
    length: Literal[10, 20, 30, 50] = 20
    mult: Literal[0.75, 1.0, 1.5, 2.0] = 1.0
    band: Literal["sd", "pct"] = "sd"
    adx: Literal["none", "lt25", "lt20"] = "none"
    slope: Literal["none", "flat"] = "none"
    atr: Literal["none", "high"] = "none"
    exit: Literal["mid", "opposite", "eod"] = "mid"
    stop: Literal["atr1.5", "atr2.5"] = "atr1.5"
