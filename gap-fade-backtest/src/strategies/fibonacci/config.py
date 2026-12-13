"""Typed config + ablation axes for the Fibonacci retracement pullback on futures (v1).

Built 2026-12-03 from the research report reports/Fibonacci trading strategies.md (the "core pullback
engine" of its ablation design): one engine, every Fibonacci level paired with non-Fibonacci placebo
levels through identical code, so the grid itself answers "does the ratio matter?".

The trade (long shown; shorts mirror it):
  leg     : an up-leg L -> H, known causally (anchor axis):
              pivotN    : the last confirmed N-bar pivot low -> the highest high since it, when an N-bar
                          pivot high confirms (N bars after the pivot bar). Leg >= 2 x ATR(14).
              overnight : the Globex overnight range (18:00 -> the first day-session bar), live from the
                          day-session open; up-leg if the high printed after the low, else a down-leg.
              prior_rth : the previous session's day-session high / low, same direction rule.
            A newer leg replaces the old one; session legs expire at their session's close.
  level   : P = H - level x (H - L). The level must not have traded between the leg's extreme and the
            moment the order goes live (first touch only).
  cancel  : the order is cancelled once a bar trades above H (the leg extended) before the fill.
  entry   : limit : buy limit at P, filled when a bar trades at least 1 tick through P, at min(open, P);
                    a bar that both makes a new high and reaches P counts as a fill (the worse case).
            close : a bar touches P and closes back above it; buy at the next bar's open.
  trend   : none / ema200 (decision close above EMA(200) of the entry bars) / vwap (above the session VWAP),
            judged at the decision close (for a limit: the close before the fill bar).
  stop    : origin  : L (the leg's start, "beyond 1.0")
            leg0.25 : P - 0.25 x (H - L)  (same leg-relative width for every level)
            atr1.5  : entry - 1.5 x ATR(14) of the decision bar
  target  : swing (H), ext1.272 (H + 0.272 x leg), ext1.618 (H + 0.618 x leg), r2 (entry + 2 x risk).
            Limit exit, needs a 1-tick trade-through; never on a limit's own fill bar; a bar that hits both
            the stop and the target is a stop (the worse case).
  Shared with the other futures families: fills at the next open for close decisions, day-session trading
  only, entries from the open until 30 minutes before the close, flat at the session close, unlevered whole
  contracts, $2.50 per contract per side and 1 tick of slippage per side (also on limit fills).

Levels: Fibonacci 0.382 / 0.5 / 0.618 / 0.705 (ICT OTE) / 0.786 and the placebos 0.45 / 0.55 / 0.66 / 0.73.

Axes (v1, 5,184 configs per market):
  timeframe 2 x anchor 4 x level 9 x trigger 2 x trend 3 x stop 3 x target 4.
"""

from __future__ import annotations

from typing import Literal

from src.utils.config_models import FrozenModel

ATR_PERIOD = 14
LAST_ENTRY_MINUTES = 30     # entries stop this many minutes before the session close
MIN_LEG_ATR = 2.0           # pivot legs: H - L >= 2 x ATR(14) at the confirmation bar
EMA_LENGTH = 200

TIMEFRAMES: tuple[str, ...] = ("5min", "15min")
ANCHORS: tuple[str, ...] = ("pivot5", "pivot10", "overnight", "prior_rth")
FIB_LEVELS: tuple[float, ...] = (0.382, 0.5, 0.618, 0.705, 0.786)
PLACEBO_LEVELS: tuple[float, ...] = (0.45, 0.55, 0.66, 0.73)
LEVELS: tuple[float, ...] = (0.382, 0.45, 0.5, 0.55, 0.618, 0.66, 0.705, 0.73, 0.786)
TRIGGERS: tuple[str, ...] = ("limit", "close")
TRENDS: tuple[str, ...] = ("none", "ema200", "vwap")
STOPS: tuple[str, ...] = ("origin", "leg0.25", "atr1.5")
TARGETS: tuple[str, ...] = ("swing", "ext1.272", "ext1.618", "r2")


class FibonacciV1Config(FrozenModel):
    symbol: str
    timeframe: Literal["5min", "15min"] = "5min"
    anchor: Literal["pivot5", "pivot10", "overnight", "prior_rth"] = "pivot5"
    level: Literal[0.382, 0.45, 0.5, 0.55, 0.618, 0.66, 0.705, 0.73, 0.786] = 0.618
    trigger: Literal["limit", "close"] = "limit"
    trend: Literal["none", "ema200", "vwap"] = "none"
    stop: Literal["origin", "leg0.25", "atr1.5"] = "origin"
    target: Literal["swing", "ext1.272", "ext1.618", "r2"] = "swing"

    @property
    def is_fib(self) -> bool:
        return self.level in FIB_LEVELS


def split_anchor(anchor: str) -> tuple[str, int]:
    """'pivot5' -> ('pivot', 5); session anchors -> (name, 0)."""
    if anchor.startswith("pivot"):
        return "pivot", int(anchor[5:])
    return anchor, 0


def split_stop(stop: str) -> tuple[str, float]:
    """'origin' -> ('origin', 0); 'leg0.25' -> ('leg', 0.25); 'atr1.5' -> ('atr', 1.5)."""
    if stop == "origin":
        return "origin", 0.0
    for k in ("leg", "atr"):
        if stop.startswith(k):
            return k, float(stop[len(k):])
    raise ValueError(f"Unknown stop {stop!r}")


def split_target(target: str) -> tuple[str, float]:
    """'swing' -> ('swing', 0); 'ext1.272' -> ('ext', 0.272) (beyond H, in legs); 'r2' -> ('r', 2.0)."""
    if target == "swing":
        return "swing", 0.0
    if target.startswith("ext"):
        return "ext", round(float(target[3:]) - 1.0, 6)
    if target.startswith("r"):
        return "r", float(target[1:])
    raise ValueError(f"Unknown target {target!r}")


# ------------------------------------------------------------------------------------------------
# v2 (2026-12-03, RTY): the user's follow-up after v1 -- map the ranges around the RTY v1 cluster
# (15m, pivot legs, close trigger, level ~0.618) instead of a single Fibonacci value. Same rules as v1;
# only the lattice changes. 15m bars only (every RTY v1 validation passer; 5m failed on both markets),
# the session anchors are dropped (0 survivors on NQ and RTY).
#   anchor 7 x level 8 x trigger 2 x trend 3 x stop 5 x target 5 = 8,400 configs.
# ------------------------------------------------------------------------------------------------
ANCHORS_V2: tuple[str, ...] = ("pivot3", "pivot5", "pivot7", "pivot10", "pivot13", "pivot16", "pivot20")
LEVELS_V2: tuple[float, ...] = (0.5, 0.55, 0.6, 0.618, 0.64, 0.66, 0.7, 0.75)
STOPS_V2: tuple[str, ...] = ("origin", "leg0.25", "atr1.0", "atr1.5", "atr2.0")
TARGETS_V2: tuple[str, ...] = ("swing", "ext1.272", "ext1.618", "ext2.0", "r2")


class FibonacciV2Config(FrozenModel):
    symbol: str
    timeframe: Literal["15min"] = "15min"
    anchor: Literal["pivot3", "pivot5", "pivot7", "pivot10", "pivot13", "pivot16", "pivot20"] = "pivot10"
    level: Literal[0.5, 0.55, 0.6, 0.618, 0.64, 0.66, 0.7, 0.75] = 0.618
    trigger: Literal["limit", "close"] = "close"
    trend: Literal["none", "ema200", "vwap"] = "none"
    stop: Literal["origin", "leg0.25", "atr1.0", "atr1.5", "atr2.0"] = "atr1.5"
    target: Literal["swing", "ext1.272", "ext1.618", "ext2.0", "r2"] = "ext1.618"

    @property
    def is_fib(self) -> bool:
        return self.level in FIB_LEVELS


# ------------------------------------------------------------------------------------------------
# v3 (2026-12-04): the transfer grid for ES, NQ, YM and GC, shaped ONLY by RTY results (v1, v2 and the
# RTY v2 holdout: #50 15m pivot10 0.618 close none atr1.5 ext1.618 passed, #18 pivot5 VWAP failed).
# 15m bars, close trigger only (limit: 0/126 RTY v2 stage-3 survivors), swing 5-16, the v2 levels
# (Fibonacci 0.618 between placebo neighbours), no 1-ATR stop and no 2R target (both failed on RTY).
#   anchor 5 x level 8 x trend 3 x stop 4 x target 4 = 1,920 configs.
# ------------------------------------------------------------------------------------------------
ANCHORS_V3: tuple[str, ...] = ("pivot5", "pivot7", "pivot10", "pivot13", "pivot16")
STOPS_V3: tuple[str, ...] = ("origin", "leg0.25", "atr1.5", "atr2.0")
TARGETS_V3: tuple[str, ...] = ("swing", "ext1.272", "ext1.618", "ext2.0")


class FibonacciV3Config(FrozenModel):
    symbol: str
    timeframe: Literal["15min"] = "15min"
    anchor: Literal["pivot5", "pivot7", "pivot10", "pivot13", "pivot16"] = "pivot10"
    level: Literal[0.5, 0.55, 0.6, 0.618, 0.64, 0.66, 0.7, 0.75] = 0.618
    trigger: Literal["close"] = "close"
    trend: Literal["none", "ema200", "vwap"] = "none"
    stop: Literal["origin", "leg0.25", "atr1.5", "atr2.0"] = "atr1.5"
    target: Literal["swing", "ext1.272", "ext1.618", "ext2.0"] = "ext1.618"

    @property
    def is_fib(self) -> bool:
        return self.level in FIB_LEVELS
