"""Typed configs + ablation axes for the intraday Donchian channel breakout on futures (v1).

The SPY/QQQ studies (../channel-breakout-backtest/: donchian_v1 3,888 configs, channel_v1 /
funnel_v1-v4 24,576 configs) ran on ETF bars before the futures data existed. This family
re-asks the question on ES and NQ futures, day session only, flat by the close.

Rule: a close beyond the Donchian channel of the previous N bars (plus an optional ATR
buffer) is a breakout. Only the FIRST close beyond the channel counts (the bar before was not
beyond it), so one breakout is one decision. It fills at the next bar's open.

What the SPY results said, and how v1 uses it:
  * long-only beat both-ways by a wide margin (ETF drift)  -> direction long / both
  * longer channels were better (55-120 bars), 10-20 the worst  -> 4 lookbacks per bar size,
    reaching back across sessions (80 x 15m = about 3 days; 160 x 5m = about 2 days)
  * exit channel = the full entry length (exit_ratio 1.0) was best, 0.25 the worst
                                                          -> trailing exit 0.5 / 1.0 / none
  * a small buffer (0-0.1 ATR) beat 0.5 on dev           -> buffer 0 / 0.25 ATR
  * EMA(200) trend filter carried the funnel_v4 survivors -> trend none / ema200
  * one confirming close beat two                         -> confirm 1 only (not an axis)
  * end-of-day exits beat 120-minute time exits           -> flat at the session close always
  * 1.5R targets with ATR stops led the Donchian ablation -> target 2R / none, stop 1.5 / 3 ATR /
    channel mid
New in v1 (not tested on SPY):
  * day_bias       : with_day = long only above today's session open, short only below it
  * entry_window   : after_1000 = no decision before the 10:00 ET bar close (skip the open's noise)
  * vol_filter     : 1.5 = the breakout bar's volume >= 1.5 x the mean of the previous 20 bars
  * max_trades_day : 1 = only the first trade of each session; 0 = no daily cap

Axes (9,216 variants per bar size; the two bar sizes are separate runs, 18,432 per market):
  channel_lookback : 15min 10, 20, 40, 80 / 5min 20, 40, 80, 160   (bars)
  exit_ratio       : 0.5, 1.0, none      (trailing exit channel of floor(N x ratio) bars:
                                          the lowest low (long) / highest high (short) of the
                                          previous M bars; none = stop / target / close only)
  buffer_atr       : 0.0, 0.25           (the close must clear the channel by this x ATR(14))
  stop             : 1.5, 3.0            (entry price -/+ that x ATR(14), ATR known before the fill)
                     mid                 (the channel midpoint at the breakout bar)
  target_r         : 2.0, none           (take profit at entry +/- 2 x the stop distance)
  direction        : long, both
  trend_filter     : none, ema200        (long only above EMA(200) of closes, short only below)
  day_bias         : none, with_day
  entry_window     : all, after_1000
  vol_filter       : off, 1.5
  max_trades_day   : 0, 1

Fixed: ATR(14) (Wilder), one confirming close, no new decision less than 30 minutes before the
session's last close, volume average over 20 bars.
"""

from __future__ import annotations

from typing import Literal

from src.utils.config_models import FrozenModel

ATR_PERIOD = 14
VOL_AVG_BARS = 20
LAST_ENTRY_CUTOFF_MINUTES = 30
ENTRY_WINDOW_START = {"all": 0, "after_1000": 10 * 60}  # earliest decision-bar CLOSE, minutes after midnight ET
# v2: windows relative to the market's own session open (GC / 6E open 08:20, CL 09:00, equity indexes 09:30;
# on the equity indexes skip_30 is the same rule as after_1000).
ENTRY_WINDOW_SKIP = {"skip_30": 30}  # earliest decision-bar CLOSE, minutes after the session's first bar opens


def entry_window_floor(entry_window: str, session_open_tod):
    """Earliest allowed decision-bar close (minutes after midnight ET) for the given session open time(s)."""
    if entry_window in ENTRY_WINDOW_START:
        return ENTRY_WINDOW_START[entry_window] + 0 * session_open_tod
    if entry_window in ENTRY_WINDOW_SKIP:
        return session_open_tod + ENTRY_WINDOW_SKIP[entry_window]
    raise ValueError(f"Unknown entry_window {entry_window!r}")

LOOKBACKS_15M: tuple[int, ...] = (10, 20, 40, 80)
LOOKBACKS_5M: tuple[int, ...] = (20, 40, 80, 160)
EXIT_RATIOS: tuple[str, ...] = ("0.5", "1.0", "none")
BUFFER_ATRS: tuple[float, ...] = (0.0, 0.25)
STOPS: tuple[str, ...] = ("1.5", "3.0", "mid")
TARGETS: tuple[str, ...] = ("2.0", "none")
DIRECTIONS: tuple[str, ...] = ("long", "both")
TREND_FILTERS: tuple[str, ...] = ("none", "ema200")
DAY_BIASES: tuple[str, ...] = ("none", "with_day")
ENTRY_WINDOWS: tuple[str, ...] = ("all", "after_1000")
VOL_FILTERS: tuple[str, ...] = ("off", "1.5")
MAX_TRADES_DAY: tuple[int, ...] = (0, 1)


def trend_ema_span(trend_filter: str) -> int | None:
    """EMA length of a trend filter ("none" -> None, "ema200" -> 200, ...)."""
    if trend_filter == "none":
        return None
    if trend_filter.startswith("ema") and trend_filter[3:].isdigit() and int(trend_filter[3:]) >= 2:
        return int(trend_filter[3:])
    raise ValueError(f"Unknown trend_filter {trend_filter!r}")


class _DonchianConfig(FrozenModel):
    symbol: str
    exit_ratio: Literal["0.5", "1.0", "none"] = "1.0"
    buffer_atr: Literal[0.0, 0.25] = 0.0
    stop: Literal["1.5", "3.0", "mid"] = "3.0"
    target_r: Literal["2.0", "none"] = "none"
    direction: Literal["long", "both"] = "long"
    trend_filter: Literal["none", "ema200"] = "none"
    day_bias: Literal["none", "with_day"] = "none"
    entry_window: Literal["all", "after_1000"] = "all"
    vol_filter: Literal["off", "1.5"] = "off"
    max_trades_day: Literal[0, 1] = 0

    @property
    def exit_lookback(self) -> int | None:
        if self.exit_ratio == "none":
            return None
        return max(1, int(self.channel_lookback * float(self.exit_ratio)))

    @property
    def stop_atr_value(self) -> float | None:
        """ATR multiple of the stop, or None for the channel-midpoint stop."""
        return None if self.stop == "mid" else float(self.stop)

    @property
    def target_r_value(self) -> float | None:
        return None if self.target_r == "none" else float(self.target_r)

    @property
    def vol_mult_value(self) -> float | None:
        return None if self.vol_filter == "off" else float(self.vol_filter)


class DonchianV1_15mConfig(_DonchianConfig):
    timeframe: Literal["15min"] = "15min"
    channel_lookback: Literal[10, 20, 40, 80] = 40


class DonchianV2_15mConfig(_DonchianConfig):
    """v2 (2026-11-29, other markets: RTY, YM, GC, CL, 6E): the v1 15m grid with the daily cap fixed at none
    (neutral on ES/NQ v1) and the entry window relative to each market's session open. 4,608 configs."""
    timeframe: Literal["15min"] = "15min"
    channel_lookback: Literal[10, 20, 40, 80] = 40
    entry_window: Literal["all", "skip_30"] = "all"
    max_trades_day: Literal[0] = 0


ENTRY_WINDOWS_V2: tuple[str, ...] = ("all", "skip_30")


class DonchianV1_5mConfig(_DonchianConfig):
    timeframe: Literal["5min"] = "5min"
    channel_lookback: Literal[20, 40, 80, 160] = 80
