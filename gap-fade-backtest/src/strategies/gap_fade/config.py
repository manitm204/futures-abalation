"""Typed config + ablation axes for fading the opening gap on futures (v1).

Built 2026-12-13 (idea #2 of the five uncorrelated-strategy ideas of 2026-12-11; the book-fit study of 2026-12-12
showed the live book is one long-equity morning bet, so a fade of the opening move is the most direct
counterweight). Folk evidence: gap-fill statistics are among the most shared day-trading edges ("most gaps fill");
the repo's ICT report ranked "opening range gap fill" third. No rigorous test of it was run in the repo.

Definitions (all from the DAY session's 1-minute bars, 09:30-16:00 NY for the equity indexes; session t trades off
the previous session with day-session bars, t - 1):
  O      = session t's first day-session open
  anchor = pc  : session t - 1's last day-session close (the classic gap: open vs prior close)
           mid : CONTROL -- the midpoint of session t - 1's day-session range ((high + low) / 2). Same rules,
                 same sizes, but the "gap" is measured to a level that is not the prior close: if fading toward
                 the midpoint works as well, the prior close is not a magnet and the edge (if any) is just
                 opening mean reversion.
  G      = O - anchor; the fade side d = -sign(G) (gap up -> short, gap down -> long)
  ATR    = mean true range of the 14 previous day sessions (TR_t = max(H_t, C_t-1) - min(L_t, C_t-1))
  gap    = |G| / ATR

Setup (one trade per session at most):
  gap_min <= gap <= gap_max (gap_max "none" = no cap: big gaps are often news / trend days)
  gap_loc = any / inside (O inside session t - 1's day-session high-low range) / outside (beyond it)
  side    = both / long (fade gap-downs only) / short (fade gap-ups only)
Entry (decision at a 1-minute bar's close, fill at the next 1-minute open, a day-session bar of the same session):
  open   : the session's first 1-minute bar (fill 09:31 for the indexes)
  conf5  : the close of the first 5-minute bracket, only if it is already back toward the anchor (d x (C - O) > 0)
  conf15 : the same with the first 15-minute bracket
  brk15  : the first 1-minute close beyond the 15-minute opening range in the fade direction (short: below the
           opening-range low), decided no later than BRK_WINDOW (45) minutes after the open
Exits (whichever comes first; a bar touching both the stop and the target is a stop):
  target : half (O + d x 0.5 x |G|, half the gap filled) / full (the anchor) / none -- a resting limit needing a
           1-tick trade-through, filled at the better of the bar's open and the target. If the target is not ahead
           of the fill, the session is skipped.
  stop   : ext (one tick beyond the session's extreme up to the decision bar) / atr0.25, atr0.5 (fill -/+ that
           many ATR) -- live inside every bar, filled at the worse of the bar's open and the stop
  exit   : 60m / 120m (market exit at the open of the first bar at or after 10:30 / 11:30 NY for the indexes) / eod
           (the session's last day-session close). An entry whose fill is at or after the exit time is skipped.

Shared with the other futures families: unlevered whole contracts, $2.50 per contract per side and 1 tick of
slippage per side (stops and targets included), day session only, nothing held overnight; the first session
after a contract roll is skipped (as in the value-area family).

Axes (v1, 11,664 configs per market):
  anchor 2 x gap_min 3 x gap_max 2 x gap_loc 3 x entry 4 x target 3 x stop 3 x exit 3 x side 3.

v2 (NQ, 2026-12-13; the user: "take those that passed [validation], or subset into a couple small groups, and then
try adding more filters / parameters ... optimizing stop loss, take profit, trailing, taking half profit"). v1 NQ
read-outs (development 2018-2022 and validation 2023-2024 only; no holdout): 60 of 160 finalists passed validation and
fell into four setups, which v2 fixes as `setup` (the rest of each v1 setting is varied below):
  A  gap to the prior close, open OUTSIDE the prior range, entry at the open, stop beyond the session extreme (26)
  B  gap to the prior close, outside, 15-minute confirmation, 0.25 ATR stop                                   (10)
  C  gap to the prior close, outside, 15-minute range break, 0.5 ATR stop                                     (3)
  D  CONTROL: gap to the prior range midpoint, any location, 15-minute confirmation, 0.5 ATR stop               (9)
New (from what gap traders use: gap size vs volatility, weekday, regime, prior-day direction, where the open sits
in the overnight range, partial targets, breakeven and trailing stops, stops a gap-width beyond the open):
  filter (one at a time): none / no_mon (skip Mondays) / with (the gap continues the previous day session's
         open-to-close move) / against (it reverses it) / on_ext (the open sits in the 25% of the overnight range
         nearest the gap direction: a gap up opening at the overnight high) / on_in (it does not) / vol_hi (ATR(14) >
         ATR(60): a high-volatility regime) / vol_lo (ATR(14) <= ATR(60))
  plan (trade management). full / half / p50 / be50 aim at the anchor: R = the distance from the fill to the
         anchor, which must still be ahead of the fill (the session is skipped otherwise, as v1 skipped a target
         that was not ahead). none / trail trade every qualifying session (a gap-down that has already rallied
         back past the prior close by the entry is kept) and measure in gaps: R = |G|.
         full (target the anchor) / half (target the fill + 0.5 R) / none (stop or time exit only) /
         p50 (half the contracts off at 0.5 R, the rest's stop moves to the entry price, target the anchor) /
         be50 (the stop moves to the entry price after 0.5 R; target the anchor) /
         trail (no target; after a 0.5-gap move the stop trails 0.25 ATR behind the best price since the fill)
         (2026-12-13 fix: the first v2 runs required the gap open for every plan, which dropped RTY's best
         no-target trades; those runs were discarded and rerun.)
  stop : base (the setup's own) / gap1 (the open -/+ 1 x the gap: one gap-width beyond the open)
  exit : 120m / eod
  v2 grid: setup 4 x gap_min 3 (0.1 / 0.25 / 0.4) x side 3 x filter 8 x plan 6 x stop 2 x exit 2 = 6,912 configs; no
  maximum gap. Every v2 config shares a 61-session warm-up (the ATR(60) of the regime filters).
"""

from __future__ import annotations

from typing import Literal

from src.utils.config_models import FrozenModel

ATR_LEN = 14                # sessions in the ATR
BRK_WINDOW = 45             # brk entries: the decision bar closes at most this many minutes after the open
SKIP_ROLL = True            # skip the first session after a contract roll

TIMEFRAMES: tuple[str, ...] = ("1min",)
ANCHORS: tuple[str, ...] = ("pc", "mid")
CONTROL_ANCHORS: tuple[str, ...] = ("mid",)
GAP_MINS: tuple[float, ...] = (0.1, 0.25, 0.4)
GAP_MAXS: tuple[str, ...] = ("1.0", "none")
GAP_LOCS: tuple[str, ...] = ("any", "inside", "outside")
ENTRIES: tuple[str, ...] = ("open", "conf5", "conf15", "brk15")
TARGETS: tuple[str, ...] = ("half", "full", "none")
STOPS: tuple[str, ...] = ("ext", "atr0.25", "atr0.5")
EXITS: tuple[str, ...] = ("60m", "120m", "eod")
SIDES: tuple[str, ...] = ("both", "long", "short")


class GapFadeV1Config(FrozenModel):
    symbol: str
    timeframe: Literal["1min"] = "1min"
    anchor: Literal["pc", "mid"] = "pc"
    gap_min: Literal[0.1, 0.25, 0.4] = 0.25
    gap_max: Literal["1.0", "none"] = "1.0"
    gap_loc: Literal["any", "inside", "outside"] = "any"
    entry: Literal["open", "conf5", "conf15", "brk15"] = "open"
    target: Literal["half", "full", "none"] = "full"
    stop: Literal["ext", "atr0.25", "atr0.5"] = "atr0.5"
    exit: Literal["60m", "120m", "eod"] = "120m"
    side: Literal["both", "long", "short"] = "both"

    @property
    def is_control(self) -> bool:
        return self.anchor in CONTROL_ANCHORS


def split_entry(entry: str) -> tuple[str, int]:
    """'open' -> ('open', 1); 'conf5' -> ('conf', 5); 'brk15' -> ('brk', 15) (bracket / opening-range minutes)."""
    if entry == "open":
        return "open", 1
    for k in ("conf", "brk"):
        if entry.startswith(k):
            m = int(entry[len(k):])
            if m < 1:
                break
            return k, m
    raise ValueError(f"Unknown entry {entry!r}")


def split_stop(stop: str) -> tuple[str, float]:
    """'ext' -> ('ext', 0.0) (one tick beyond the session extreme, plus 0 x ATR); 'atr0.5' -> ('atr', 0.5);
    v2 'gap1' -> ('gap', 1.0) (the open -/+ 1 x the gap)."""
    if stop == "ext":
        return "ext", 0.0
    if stop.startswith("gap"):
        return "gap", float(stop[3:])
    if stop.startswith("atr"):
        return "atr", float(stop[3:])
    raise ValueError(f"Unknown stop {stop!r}")


def split_target(target: str) -> float:
    """Share of the gap the target fills: half 0.5, full 1.0, none NaN."""
    return {"half": 0.5, "full": 1.0, "none": float("nan")}[target]


def split_exit(exit_: str) -> int | None:
    """'60m' -> 60 minutes after the open; 'eod' -> None (the session close)."""
    if exit_ == "eod":
        return None
    if exit_.endswith("m"):
        return int(exit_[:-1])
    raise ValueError(f"Unknown exit {exit_!r}")


def split_gap_max(v: str) -> float:
    return float("inf") if v == "none" else float(v)


# ---- v2 (NQ) ---------------------------------------------------------------------------------------------------
V2_SETUPS: dict[str, tuple[str, str, str, str]] = {   # setup -> (anchor, gap_loc, entry, base stop)
    "A": ("pc", "outside", "open", "ext"),
    "B": ("pc", "outside", "conf15", "atr0.25"),
    "C": ("pc", "outside", "brk15", "atr0.5"),
    "D": ("mid", "any", "conf15", "atr0.5"),
}
V2_SETUP_KEYS: tuple[str, ...] = tuple(V2_SETUPS)
V2_GAP_MINS: tuple[float, ...] = (0.1, 0.25, 0.4)
V2_FILTERS: tuple[str, ...] = ("none", "no_mon", "with", "against", "on_ext", "on_in", "vol_hi", "vol_lo")
V2_PLANS: tuple[str, ...] = ("full", "half", "none", "p50", "be50", "trail")
V2_STOPS: tuple[str, ...] = ("base", "gap1")
V2_EXITS: tuple[str, ...] = ("120m", "eod")
ACT_F = 0.5          # p50 / be50 / trail activate at 0.5 R
TRAIL_ATR = 0.25     # trail distance, x ATR
ON_F = 0.25          # on_ext: the open within this share of the overnight range from its gap-side extreme
VOL_LEN = 60         # the regime filter's slow ATR
VOL_RATIO = 1.0      # vol_hi: ATR(14) > VOL_RATIO x ATR(60)
V2_WARMUP = VOL_LEN + 1


class GapFadeV2Config(FrozenModel):
    symbol: str
    timeframe: Literal["1min"] = "1min"
    setup: Literal["A", "B", "C", "D"] = "A"
    gap_min: Literal[0.1, 0.25, 0.4] = 0.25
    side: Literal["both", "long", "short"] = "both"
    filter: Literal["none", "no_mon", "with", "against", "on_ext", "on_in", "vol_hi", "vol_lo"] = "none"
    plan: Literal["full", "half", "none", "p50", "be50", "trail"] = "full"
    stop: Literal["base", "gap1"] = "base"
    exit: Literal["120m", "eod"] = "120m"

    @property
    def is_control(self) -> bool:
        return self.setup == "D"


# ---- v2 RTY / YM (2026-12-13): explicit axes around each market's v1 validation passers -------------------------
# RTY v1: 8 of 9 passers were LONG-only fades of gap-downs to the prior close with a 15-minute confirmation or range
#   break, open anywhere / inside the prior range, no target (session close or 10:30).
# YM v1: 11 of 13 passers were one setup: gap to the prior close opening OUTSIDE the prior range, 15-minute
#   confirmation, 0.25 ATR stop, both sides.
# Both grids keep that core, test new values around it (confirmation windows, stop sizes, smaller gaps) and add the
# v2 filters and trade management (same definitions as the NQ v2 grid; same 61-session warm-up).
RTY2_AXES: dict[str, tuple] = {
    "anchor": ("pc",), "gap_min": (0.05, 0.1, 0.2), "gap_loc": ("any", "inside"),
    "entry": ("conf10", "conf15", "conf20", "brk15"), "stop": ("ext", "atr0.25", "gap1"), "side": ("long",),
    "filter": V2_FILTERS, "plan": ("none", "full", "be50", "trail"), "exit": ("60m", "eod"),
}   # 3 x 2 x 4 x 3 x 8 x 4 x 2 = 4,608
YM2_AXES: dict[str, tuple] = {
    "anchor": ("pc",), "gap_min": (0.05, 0.1, 0.25), "gap_loc": ("outside",),
    "entry": ("conf10", "conf15", "conf20", "conf30"), "stop": ("atr0.15", "atr0.25", "atr0.35", "gap1"),
    "side": ("both", "long"), "filter": V2_FILTERS, "plan": ("full", "none", "be50"), "exit": ("120m", "eod"),
}   # 3 x 4 x 4 x 2 x 8 x 3 x 2 = 4,608


class GapFadeV2XConfig(FrozenModel):
    """v2 with explicit axes (RTY / YM): every setting is its own axis instead of a fixed `setup`."""
    symbol: str
    timeframe: Literal["1min"] = "1min"
    anchor: Literal["pc", "mid"] = "pc"
    gap_min: Literal[0.05, 0.1, 0.2, 0.25, 0.4] = 0.1
    gap_loc: Literal["any", "inside", "outside"] = "any"
    entry: Literal["open", "conf5", "conf10", "conf15", "conf20", "conf30", "brk10", "brk15", "brk30"] = "conf15"
    stop: Literal["ext", "atr0.15", "atr0.25", "atr0.35", "atr0.5", "gap0.5", "gap1"] = "atr0.25"
    side: Literal["both", "long", "short"] = "both"
    filter: Literal["none", "no_mon", "with", "against", "on_ext", "on_in", "vol_hi", "vol_lo"] = "none"
    plan: Literal["full", "half", "none", "p50", "be50", "trail"] = "full"
    exit: Literal["60m", "120m", "eod"] = "120m"

    @property
    def is_control(self) -> bool:
        return self.anchor in CONTROL_ANCHORS
