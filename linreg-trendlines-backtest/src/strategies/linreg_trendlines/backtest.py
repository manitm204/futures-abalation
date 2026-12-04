"""Bar-based backtester for Linreg & Trendlines on futures (see config.py for the rules).

Bars, sessions and the day-session view are the Trendline Hedge's (`THData`, `aggregate_all_hours`):
indicators run on ALL-HOURS bars anchored at 18:00 NY; the 15m Donchian-trendline filter runs on
all-hours 15m bars re-aggregated from the entry bars and is used only once its bar has CLOSED.

Timing (indices are all-hours bar indices):
  * Decision at bar k's close, fill at bar k+1's open, which must be a day-session bar of the same
    session, inside [session open, session close - LAST_ENTRY_MINUTES).
  * Flat at bar k's close only: an exit signal at bar j fills at bar j+1's open, so no entry decision
    can be bar j itself; it can be bar j+1. After a stop at bar s the next decision can be bar s.
  * Exit: the close of bar j (j >= the fill bar) is below the Chandelier long stop as it stood at bar
    j-1 (everget's `close < longStopPrev`, which flips its direction to short); filled at bar j+1's open.
  * Optional stop: fill open - stop_atr x ATR(14)[k], live intrabar from the fill bar through the last
    bar held; fills at the worse of the bar's open and the stop, with stop slippage.
  * Session close: anything open at the close of the session's last day-session bar exits at that close.
  * Entry label: "linreg" when the regression break fired on the decision bar, else "trendline".
Sizing, fills and costs are the futures families' own (CostModel): as many whole contracts as equity
covers at full contract value, $2.50 per contract per side, 1 tick of slippage per side.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

import numpy as np
import polars as pl

from src.strategies.linreg_trendlines import indicators as ind
from src.strategies.linreg_trendlines import pine
from src.strategies.linreg_trendlines.config import ATR_STOP_PERIOD, LAST_ENTRY_MINUTES
from src.strategies.trendline_hedge.backtest import (  # noqa: F401  (re-exports)
    EOD_EXIT,
    FORCED,
    SIGNAL_EXIT,
    STOP_EXIT,
    CostModel,
    SimResult,
    THData,
    aggregate_all_hours,
    align_htf,
    scale_variable_costs,
)
from src.utils.config_models import ExecutionConfig

LINREG, TRENDLINE = "linreg", "trendline"
SIGNAL_LRU = 8


class LTData(THData):
    """THData plus bar volume and epoch-millisecond bar times (the trendlines live in time, xloc.bar_time)."""

    def __init__(self, bars: pl.DataFrame) -> None:
        super().__init__(bars)
        self.vol = self._df["volume"].to_numpy().astype(float)
        self.t_ms = self.A.ts // 1000


@dataclass(frozen=True)
class LTParams:
    """Free-valued strategy parameters (the config class restricts values to the grid lattice).
    The fields after `stop_atr` are the script's / brief's fixed settings; stage 4 moves some."""

    symbol: str
    timeframe: str
    setups: str                # both / linreg / trendline
    lr_length: int
    lr_band: float
    tl_set: str                # both / primary / secondary
    vwap_filter: str           # on / off
    dn_filter: str             # on / off
    ce_mult: float
    stop_atr: float | None
    tl_primary_len: int = 25
    tl_secondary_len: int = 10
    tl_primary_ext: int = 2    # "50" -> 2 x 25 bars
    tl_secondary_ext: int = 1  # "25" -> 1 x 25 bars
    log_chart: bool = True
    pivot_tie: str = "left_strict"
    dn_length: int = 60
    dn_tf: int = 15
    ce_atr_len: int = 22
    ce_lookback: int = 22
    last_entry: int = LAST_ENTRY_MINUTES

    @classmethod
    def from_config(cls, cfg) -> "LTParams":
        return cls(cfg.symbol, cfg.timeframe, cfg.setups, int(cfg.lr_length), float(cfg.lr_band), cfg.tl_set,
                   cfg.vwap_filter, cfg.dn_filter, float(cfg.ce_mult), cfg.stop_atr_value)

    @property
    def uses_linreg(self) -> bool:
        return self.setups in ("both", LINREG)

    @property
    def uses_trendline(self) -> bool:
        return self.setups in ("both", TRENDLINE)


def as_params(cfg) -> LTParams:
    return cfg if isinstance(cfg, LTParams) else LTParams.from_config(cfg)


@dataclass
class Signals:
    long: np.ndarray           # entry decision (any setup, all filters, the window)
    lr: np.ndarray             # the regression break fired (label)
    exit: np.ndarray           # close < previous Chandelier long stop
    atr: np.ndarray            # ATR(14) of the entry bars (stop distance)


def _tl_breaks(data: LTData, p: LTParams, which: str) -> np.ndarray:
    A = data.A
    length, ext = (p.tl_primary_len, p.tl_primary_ext) if which == "primary" else (p.tl_secondary_len, p.tl_secondary_ext)
    def _run():
        lines = ind.parkf_falling_lines(A.o, A.h, A.l, A.c, data.t_ms, length=length, ext_mult=ext,
                                        log_chart=p.log_chart, tie=p.pivot_tie)
        return ind.trendline_breaks(A.c, data.t_ms, lines, log_chart=p.log_chart)
    return data.cached(("tl", length, ext, p.log_chart, p.pivot_tie), _run)


def signals(data: LTData, p: LTParams) -> Signals:
    key = ("signals", p.setups, p.lr_length, p.lr_band, p.tl_set, p.vwap_filter, p.dn_filter, p.ce_mult,
           p.tl_primary_len, p.tl_secondary_len, p.tl_primary_ext, p.tl_secondary_ext, p.log_chart, p.pivot_tie,
           p.dn_length, p.dn_tf, p.ce_atr_len, p.ce_lookback, p.last_entry)
    lru = data._signals
    if key in lru:
        lru[key] = lru.pop(key)
        return lru[key]
    out = _build_signals(data, p)
    lru[key] = out
    while len(lru) > SIGNAL_LRU:
        lru.pop(next(iter(lru)))
    return out


def _build_signals(data: LTData, p: LTParams) -> Signals:
    A = data.A
    N = A.n
    zeros = np.zeros(N, bool)
    if p.uses_linreg:
        ch = data.cached(("lr", p.lr_length), lambda: ind.linreg_channel(A.c, p.lr_length))
        lr = ind.linreg_breaks(A.c, ch["mid"], ch["sd"], p.lr_band)
    else:
        lr = zeros
    if p.uses_trendline:
        if p.tl_set not in ("both", "primary", "secondary"):
            raise ValueError(f"Unknown tl_set {p.tl_set!r}")
        tl = zeros.copy()
        for which in ("primary", "secondary"):
            if p.tl_set in ("both", which):
                tl |= _tl_breaks(data, p, which)
    else:
        tl = zeros
    go = lr | tl
    if p.vwap_filter == "on":
        vw = data.cached(("vwap",), lambda: ind.session_vwap(A.h, A.l, A.c, data.vol, A.session))
        with np.errstate(invalid="ignore"):
            go = go & (A.c > vw)
    elif p.vwap_filter != "off":
        raise ValueError(f"Unknown vwap_filter {p.vwap_filter!r}")
    if p.dn_filter == "on":
        H = data.htf(p.dn_tf)
        st = data.cached(("dnstate", p.dn_tf, p.dn_length),
                         lambda: ind.donchian_state(H.h, H.l, H.c, length=p.dn_length))
        go = go & (align_htf(A.avail, H.avail, st) == 1)
    elif p.dn_filter != "off":
        raise ValueError(f"Unknown dn_filter {p.dn_filter!r}")
    nx = np.minimum(np.arange(N) + 1, max(N - 1, 0))
    go = go & data.fill_ok & (data.from_open[nx] >= 0) & (data.to_close[nx] > p.last_entry)

    def _ls():
        hi = data.cached(("highest_c", p.ce_lookback), lambda: pine.highest(A.c, p.ce_lookback))
        at = data.cached(("atr", p.ce_atr_len), lambda: pine.atr(A.h, A.l, A.c, p.ce_atr_len))
        return ind.chandelier_long_stop(A.c, hi, at, p.ce_mult)
    ls = data.cached(("ce_ls", p.ce_atr_len, p.ce_lookback, p.ce_mult), _ls)
    ls1 = np.concatenate([[np.nan], ls[:-1]])
    with np.errstate(invalid="ignore"):
        ex = A.c < ls1
    atr = data.cached(("atr", ATR_STOP_PERIOD), lambda: pine.atr(A.h, A.l, A.c, ATR_STOP_PERIOD))
    return Signals(long=go, lr=go & lr, exit=ex, atr=atr)


# ------------------------------------------------------------------------------------------------
# simulation
# ------------------------------------------------------------------------------------------------

def exit_plan(data: LTData, sig: Signals, e: int, stop: float) -> tuple[int, str, float]:
    """(exit bar, reason, raw exit price before slippage) of a long filled at bar e's open."""
    A = data.A
    L = int(data.sess_last_ah[e])
    hits = np.flatnonzero(sig.exit[e:L])            # exit decisions on bars e..L-1 (L flattens instead)
    j0 = e + int(hits[0]) if len(hits) else None
    last_held = j0 if j0 is not None else L
    if math.isfinite(stop):
        seg = A.l[e:last_held + 1] <= stop
        if seg.any():
            s = e + int(np.argmax(seg))
            return s, STOP_EXIT, min(A.o[s], stop)
    if j0 is not None:
        return j0 + 1, SIGNAL_EXIT, A.o[j0 + 1]
    return L, (FORCED if L == A.n - 1 else EOD_EXIT), A.c[L]


def simulate_lt(
    data: LTData,
    cfg,
    *,
    exec_config: ExecutionConfig,
    starting_equity: float,
    entry_delay_bars: int = 0,
    missed_entry_frac: float = 0.0,
    stress_seed: int = 0,
) -> SimResult:
    """Execution-stress knobs (default off): `entry_delay_bars` fills every entry that many extra
    bars late (still in the decision's fill session and before its last bar, else skipped);
    `missed_entry_frac` drops that fraction of entry decisions (the account stays flat)."""
    p = as_params(cfg)
    sig = signals(data, p)
    A = data.A
    N = A.n
    costs = CostModel.for_symbol(exec_config, p.symbol)
    rng = np.random.default_rng(stress_seed) if missed_entry_frac > 0 else None
    cand = np.flatnonzero(sig.long)
    rows: list[tuple] = []
    equity = starting_equity
    pos = 0
    while pos < len(cand):
        k = int(cand[pos])
        setup = LINREG if sig.lr[k] else TRENDLINE
        if rng is not None and rng.random() < missed_entry_frac:
            pos += 1
            continue
        e = k + 1 + entry_delay_bars
        if e >= N or not A.is_rth[e] or A.session[e] != A.session[k + 1] or data.last_rth[e] and entry_delay_bars:
            pos += 1
            continue
        base = A.o[e]
        fill_px = costs.fill(base, "buy")
        stop = float("nan")
        if p.stop_atr is not None:
            a = sig.atr[k]
            if not (math.isfinite(a) and a > 0):
                pos += 1
                continue
            stop = base - p.stop_atr * a
        qty = costs.size(equity, fill_px, fill_px - A.price_adj[e])
        if qty <= 0:
            pos += 1
            continue
        x, why, raw = exit_plan(data, sig, e, stop)
        exit_px = costs.fill(raw, "sell", stop=why == STOP_EXIT)
        com = costs.commission(qty)
        realized = (exit_px - fill_px) * qty - 2 * com
        rows.append((k, int(data.pos_of[e]), int(data.pos_of[x]), qty, fill_px, exit_px, com, realized,
                     why == FORCED, why, stop, base, 1, setup, e, x))
        equity += realized
        if why == FORCED:
            break
        pos = int(np.searchsorted(cand, x))          # flat from bar x's decision on
    cols = list(zip(*rows)) if rows else [()] * 16
    f, i64 = (lambda a: np.asarray(a, dtype=float)), (lambda a: np.asarray(a, dtype=np.int64))
    return SimResult(
        trades=[], equity_curve=[],
        signal_idx=i64(cols[0]), entry_idx=i64(cols[1]), exit_idx=i64(cols[2]), quantity=f(cols[3]),
        entry_px=f(cols[4]), exit_px=f(cols[5]), entry_commission=f(cols[6]), realized_pnl=f(cols[7]),
        forced_close=np.asarray(cols[8], dtype=bool), exit_reason=np.asarray(cols[9], dtype=object),
        stop_level=f(cols[10]), entry_base=f(cols[11]), side=i64(cols[12]),
        setup=np.asarray(cols[13], dtype=object), entry_ah=i64(cols[14]), exit_ah=i64(cols[15]),
        stressed=bool(entry_delay_bars or missed_entry_frac),
    )


def with_values(p: LTParams, **kw) -> LTParams:
    return replace(p, **kw)
