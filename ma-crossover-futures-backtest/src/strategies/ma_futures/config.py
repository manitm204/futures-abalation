"""Typed config + ablation axes for the moving-average crossover on futures (v1).

The SPY/QQQ studies (../ma-crossover-backtest/: ma_v1 60,000 configs, ma_v2 248,832 configs) were
long only, held overnight, on ETF bars. Their best validation picks (Sharpe 1.3, PF 1.6) rode the
2023-24 rally with ~60% time in market. This family re-asks the question on ES and NQ futures with a
deliberately WIDE grid (the SPY optimum need not carry over), long/short, and two holding styles:

  hold = overnight : the classic always-in-the-trend crossover. Enter when the fast MA crosses the
                     slow MA, hold across sessions until it crosses back (or the stop is hit).
  hold = session   : the same signal and regime, but flat at every session close (what a Topstep
                     account can trade). While the regime still holds, the trade is re-entered at the
                     next session's first bar open.
Comparing the two shows whether a result comes from the overnight drift or from the day session.

Rule (decided at bar k's close, fills at bar k+1's open):
  regime_k = sign(fast_k - slow_k), fast / slow = MA(fast_length) / MA(slow_length) of closes (both
  EMAs or both SMAs). A "run" is a stretch of bars with the same non-zero regime; it is tradable
  ("armed") only if it started with a real cross (the bar before had both MAs defined). The first
  bar of an armed run where the filters hold, while flat, is the entry decision. A stop-out ends the
  run (no re-entry until the next cross). A cross back exits at the next bar's open; with
  direction = both the opposite trade enters at that same open (stop and reverse).

Axes (5,184 configs per market, both bar sizes in one run):
  timeframe   : 5min, 15min
  ma_type     : EMA, SMA                       (fast and slow use the same type)
  fast_length : 2, 3, 5, 8, 13, 21             (bars)
  slow_length : 34, 55, 89, 144, 233, 377      (bars; 377 x 15m = about 14 sessions, 377 x 5m = about 5)
  direction   : long, both
  hold        : session, overnight
  stop        : none, 1.5, 3.0                 (x ATR(14) known before the fill; none = cross / close only)
  adx_filter  : off, 20, 30                    (Wilder ADX(14) at the decision bar >= 20 / 30)

Fixed: ATR(14) and ADX(14) Wilder; session mode makes no new decision less than 30 minutes before
the session's last close except on the last bar itself (that decision fills at the next session open).
"""

from __future__ import annotations

from typing import Literal

from src.utils.config_models import FrozenModel

ATR_PERIOD = 14
ADX_PERIOD = 14
LAST_ENTRY_CUTOFF_MINUTES = 30

TIMEFRAMES: tuple[str, ...] = ("5min", "15min")
MA_TYPES: tuple[str, ...] = ("EMA", "SMA")
FAST_LENGTHS: tuple[int, ...] = (2, 3, 5, 8, 13, 21)
SLOW_LENGTHS: tuple[int, ...] = (34, 55, 89, 144, 233, 377)
DIRECTIONS: tuple[str, ...] = ("long", "both")
HOLDS: tuple[str, ...] = ("session", "overnight")
STOPS: tuple[str, ...] = ("none", "1.5", "3.0")
ADX_FILTERS: tuple[str, ...] = ("off", "20", "30")


class MAFuturesV1Config(FrozenModel):
    symbol: str
    timeframe: Literal["5min", "15min"] = "15min"
    ma_type: Literal["EMA", "SMA"] = "EMA"
    fast_length: Literal[2, 3, 5, 8, 13, 21] = 8
    slow_length: Literal[34, 55, 89, 144, 233, 377] = 89
    direction: Literal["long", "both"] = "long"
    hold: Literal["session", "overnight"] = "session"
    stop: Literal["none", "1.5", "3.0"] = "none"
    adx_filter: Literal["off", "20", "30"] = "off"

    @property
    def stop_atr_value(self) -> float | None:
        return None if self.stop == "none" else float(self.stop)

    @property
    def min_adx_value(self) -> float | None:
        return None if self.adx_filter == "off" else float(self.adx_filter)
