"""Typed config + ablation axes for the Market Profile value-area "80% rule" on futures (v1).

Built 2026-12-11 (the user picked it from five uncorrelated-strategy ideas: it should earn on balanced,
two-sided days, the days the breakout / trend book cannot use). Source: James Dalton, *Mind Over Markets*
and *Markets in Profile*: when the market opens outside the previous session's value area and is then
accepted back inside it, it tends to traverse the whole value area. No rigorous test of the rule was found.

Profile (built from the PREVIOUS day session's 1-minute bars; RTH only, 09:30-16:00 NY for the equity
indexes; price bins of one tick):
  vol   : each 1-minute bar's volume spread evenly over the ticks from its low to its high
  tpo   : time at price -- each 30-minute bracket of the session marks every tick from its low to its high once
          (Market Profile's original letters; no volume used)
  range : CONTROL -- a band centred on the session's range midpoint ((high + low) / 2) whose width is
          c x (high - low), c = the median of (vol value-area width / range) over the last CAL_SESSIONS sessions.
          The same median width as the volume value area, but placed from price alone: it tests whether the
          volume (or time) location of value matters at all.
  POC (point of control) = the bin with the most volume / time (ties: nearest the range midpoint, then the
  lower bin); for `range` it is the band's centre. Value area = start at the POC and add the larger of the next
  bin above / below one bin at a time (both on a tie) until `va` (60 / 70%) of the session total is inside.
  VAH / VAL = the top / bottom bin of that area. No session trades until the control width is defined, so every
  profile type covers the same span; the first session after a contract roll is skipped.

Setup (long shown; shorts mirror every rule; at most one trade per session):
  1. the session's first day-session open is below the previous session's VAL (short: above its VAH);
     `open_loc` = any / in_range (the open is still inside the previous session's high-low range) / gap (outside it);
     `prior_close` = any / inside (the previous session closed inside its own value area: a balanced day)
  2. acceptance, the FIRST time it happens: `accept` = 1m / 5m / 30m (the close of a 1-, 5- or 30-minute
     bracket counted from the session open is inside [VAL, VAH]) or 2x30m (two consecutive 30-minute bracket
     closes inside: Dalton's "two time periods"); the decision is that bracket's last 1-minute bar
  3. only if the decision bar closes no later than `window` minutes after the session open (120 = 11:30 NY,
     270 = 14:00 NY for the indexes); fill at the next 1-minute bar's open (market order)
Exits (whichever comes first; a bar that hits both the stop and the target is a stop):
  target  : poc (the POC) / far (the far edge: VAH for a long) / eod (none) -- a resting limit that needs a
            1-tick trade-through and fills at the better of the bar's open and the target
  stop    : ext (one tick beyond the session's extreme so far: the low before the long re-entered value) /
            va0.25, va0.5 (entry -/+ 0.25 or 0.5 x the value-area width) -- live inside every bar, fills at the
            worse of the bar's open and the stop
  invalidate: on = a 30-minute bracket closes back outside the value area on the entry side (long: below VAL)
            -> exit at the next open; off = no such exit
  session : flat at the session's last day-session close.

Shared with the other futures families: unlevered whole contracts, $2.50 per contract per side and 1 tick of
slippage per side (stops and targets included), day session only, nothing held overnight.

Axes (v1, 5,184 configs per market):
  profile 3 x va 2 x accept 4 x window 2 x open_loc 3 x prior_close 2 x target 3 x stop 3 x invalidate 2.

v2 (2026-12-11, after v1 on ES / NQ / RTY; the user: "take what we learned, shrink some stuff ... make the suite
even bigger", different settings per market allowed). v1 read-outs (2018-2022 development, 2023-2024 validation;
no holdout): the POC target was the worst value on every market; the 1-minute acceptance was the worst on ES / NQ;
open_loc = gap and prior_close = inside mostly failed the trade-count gate; on NQ / ES the profit came almost
entirely from SHORTS (open above value, accepted back inside within ~30 minutes, held to the close).
  dropped : target poc; open_loc and prior_close (fixed at "any"); acceptance 1m on the index grid
  widened : va 50-80%; acceptance 15m / 30m / 2x30m / 60m; stop up to 1.0 x the value-area width
  new     : side   = both / long (long setups only) / short (short setups only)
            open_dist = any / near (the open is at most OPEN_DIST_F x the value-area width outside value) /
                     far (more than that)
            target beyond = the far edge + TARGET_F x the value-area width (a long's target above VAH)
  v2 index grid (ES / NQ / YM), 15,552 configs per market:
    profile 3 x va 4 x accept 4 x window 2 x side 3 x target 3 x stop 3 x invalidate 2 x open_dist 3
  v2 RTY grid (its v1 pattern differs: the range control, 1/5-minute acceptance, the extreme stop and invalidation
  off), 5,184 configs:
    profile 3 x va 4 x accept 4 (1m / 5m / 30m / 2x30m) x window 2 x side 3 x target 3 x stop 2 (ext / va0.5)
    x invalidate 1 (off) x open_dist 3
"""

from __future__ import annotations

from typing import Literal

from src.utils.config_models import FrozenModel

CAL_SESSIONS = 60           # width calibration window of the range control (sessions)
TPO_MINUTES = 30            # TPO bracket length
INVALIDATE_MINUTES = 30     # bracket length of the invalidation exit
SKIP_ROLL = True            # skip the first session after a contract roll

TIMEFRAMES: tuple[str, ...] = ("1min",)
PROFILES: tuple[str, ...] = ("vol", "tpo", "range")
CONTROL_PROFILES: tuple[str, ...] = ("range",)
VAS: tuple[float, ...] = (0.6, 0.7)
ACCEPTS: tuple[str, ...] = ("1m", "5m", "30m", "2x30m")
WINDOWS: tuple[int, ...] = (120, 270)
OPEN_LOCS: tuple[str, ...] = ("any", "in_range", "gap")
PRIOR_CLOSES: tuple[str, ...] = ("any", "inside")
TARGETS: tuple[str, ...] = ("poc", "far", "eod")
STOPS: tuple[str, ...] = ("ext", "va0.25", "va0.5")
INVALIDATES: tuple[str, ...] = ("off", "on")

OPEN_DIST_F = 0.5           # v2 open_dist threshold (x the value-area width)
TARGET_F = 0.5              # v2 target "beyond": far edge + this x the value-area width
V2_VAS: tuple[float, ...] = (0.5, 0.6, 0.7, 0.8)
V2_ACCEPTS: tuple[str, ...] = ("15m", "30m", "2x30m", "60m")
V2_RTY_ACCEPTS: tuple[str, ...] = ("1m", "5m", "30m", "2x30m")
V2_SIDES: tuple[str, ...] = ("both", "long", "short")
V2_TARGETS: tuple[str, ...] = ("far", "eod", "beyond")
V2_STOPS: tuple[str, ...] = ("ext", "va0.5", "va1.0")
V2_RTY_STOPS: tuple[str, ...] = ("ext", "va0.5")
V2_RTY_INVALIDATES: tuple[str, ...] = ("off",)
V2_OPEN_DISTS: tuple[str, ...] = ("any", "near", "far")
# v3 (ZN / 6E, 2026-12-12): a small falsification grid on non-index markets (day session 08:20-15:00 NY from the
# data, so window 120 = by 10:20 and 270 = by 12:50). Does a volume / TPO profile beat the price-only control?
V3_VAS: tuple[float, ...] = (0.6, 0.7)
V3_ACCEPTS: tuple[str, ...] = ("15m", "30m", "60m")
V3_TARGETS: tuple[str, ...] = ("far", "eod")
V3_STOPS: tuple[str, ...] = ("ext", "va0.5")
V3_INVALIDATES: tuple[str, ...] = ("off",)
V3_OPEN_DISTS: tuple[str, ...] = ("any", "far")


class ValueAreaV1Config(FrozenModel):
    symbol: str
    timeframe: Literal["1min"] = "1min"
    profile: Literal["vol", "tpo", "range"] = "vol"
    va: Literal[0.6, 0.7] = 0.7
    accept: Literal["1m", "5m", "30m", "2x30m"] = "2x30m"
    window: Literal[120, 270] = 270
    open_loc: Literal["any", "in_range", "gap"] = "any"
    prior_close: Literal["any", "inside"] = "any"
    target: Literal["poc", "far", "eod"] = "far"
    stop: Literal["ext", "va0.25", "va0.5"] = "ext"
    invalidate: Literal["off", "on"] = "off"

    @property
    def is_control(self) -> bool:
        return self.profile in CONTROL_PROFILES


class ValueAreaV2Config(FrozenModel):
    """v2: open_loc / prior_close are gone (always "any"); side and open_dist are new; target beyond is new."""
    symbol: str
    timeframe: Literal["1min"] = "1min"
    profile: Literal["vol", "tpo", "range"] = "vol"
    va: Literal[0.5, 0.6, 0.7, 0.8] = 0.7
    accept: Literal["1m", "5m", "15m", "30m", "2x30m", "60m"] = "30m"
    window: Literal[120, 270] = 270
    side: Literal["both", "long", "short"] = "both"
    target: Literal["far", "eod", "beyond"] = "eod"
    stop: Literal["ext", "va0.5", "va1.0"] = "ext"
    invalidate: Literal["off", "on"] = "off"
    open_dist: Literal["any", "near", "far"] = "any"

    @property
    def is_control(self) -> bool:
        return self.profile in CONTROL_PROFILES


def split_accept(accept: str) -> tuple[int, int]:
    """'30m' -> (30, 1) (bracket minutes, consecutive closes inside); '2x30m' -> (30, 2)."""
    n = 1
    s = accept
    if "x" in s:
        k, s = s.split("x", 1)
        n = int(k)
    if not s.endswith("m"):
        raise ValueError(f"Unknown accept {accept!r}")
    m = int(s[:-1])
    if m < 1 or n < 1:
        raise ValueError(f"Unknown accept {accept!r}")
    return m, n


def split_stop(stop: str) -> tuple[str, float]:
    """'ext' -> ('ext', 0.0) (one tick beyond the session extreme, plus 0 x the VA width);
    'va0.25' -> ('va', 0.25) (entry -/+ 0.25 x the value-area width)."""
    if stop == "ext":
        return "ext", 0.0
    if stop.startswith("va"):
        return "va", float(stop[2:])
    raise ValueError(f"Unknown stop {stop!r}")
