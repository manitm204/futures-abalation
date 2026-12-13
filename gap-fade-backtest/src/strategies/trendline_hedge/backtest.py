"""Bar-based backtester for the Trendline Hedge on futures (see config.py for the rules).

Bars. The funnel hands this family ALL-HOURS bars of the entry timeframe (`aggregate_all_hours`:
CME Globex bars anchored at 18:00 NY, the way TradingView draws them; a bar is a day-session bar
only if every minute in it is `is_regular_session`). Every indicator runs on those all-hours bars;
the 15m trend EMAs and the 1h RSI run on all-hours bars of that size re-aggregated from the entry
bars. A higher-timeframe value is used only once its bar has CLOSED (nominal close <= the entry
bar's close).

Timing (indices below are all-hours bar indices):
  * Decision at bar k's close, fill at bar k+1's open, which must be a day-session bar of the same
    session. A pre-open bar (NQ 09:25) can therefore fill at the session's first open.
  * Windows apply to the FILL bar, in minutes from that session's first day-session bar:
    Two-Way [0, tw_cutoff); Donchian from 0 until DN_LAST_ENTRY_MINUTES before the session close.
  * Flat at bar k's close only: an exit signal at bar j fills at bar j+1's open, so no entry decision
    can be bar j itself; it can be bar j+1. After a stop at bar s the next decision can be bar s.
  * Session close: anything open at the close of the session's last day-session bar exits at that
    close (also on early-close days). Nothing is held overnight.
  * Exits: Two-Way when the Chandelier flips against the trade (buy/sell signal at bar j); Donchian
    when the close crosses under the midpoint or the rising lower line (orig) / the midpoint (mid).
  * Optional stop: fill open -/+ stop_atr x ATR(14)[k] (the ATR known at the decision), live
    intrabar from the fill bar through the last bar held; fills at the worse of the bar's open and
    the stop, with stop slippage.
  * Same-bar tie while flat: the Donchian setup wins. Two-Way bars with both a long and a short
    alert are skipped.
Sizing, fills and costs are the futures families' own (src/strategies/mean_reversion/backtest.py
CostModel): as many whole contracts as equity covers at full contract value, $2.50 per contract
per side, 1 tick of slippage per side.

SimResult indices: `entry_idx` / `exit_idx` are DAY-SESSION bar indices (the arrays THData exposes
to the shared mark-to-market code); `signal_idx` is the all-hours decision bar.
"""

from __future__ import annotations

import ctypes
import math
from dataclasses import dataclass, replace

import numpy as np
import polars as pl

from src.data.aggregation import AGG_INTERVAL_MINUTES
from src.strategies.mean_reversion.backtest import CostModel, scale_variable_costs  # noqa: F401  (re-export)
from src.strategies.trendline_hedge import indicators as ind
from src.strategies.trendline_hedge import pine
from src.strategies.trendline_hedge.config import ATR_STOP_PERIOD, DN_LAST_ENTRY_MINUTES
from src.utils.config_models import ExecutionConfig

SIGNAL_EXIT, EOD_EXIT, STOP_EXIT, FORCED = "signal_exit", "eod_exit", "stop_exit", "forced_close"
TWOWAY, DONCHIAN = "twoway", "donchian"
SESSION_ANCHOR_MIN = 18 * 60   # 18:00 NY, CME Globex open
_US_PER_MIN = 60_000_000
SIGNAL_LRU = 8
INDICATOR_LRU = 32   # cached indicator results per data object (random stage-6 perturbations never repeat a key)

try:   # the trendline builders allocate many small arrays; glibc keeps them unless trimmed
    _malloc_trim = ctypes.CDLL("libc.so.6").malloc_trim
except (OSError, AttributeError):   # non-glibc platforms
    _malloc_trim = None


def _trim() -> None:
    if _malloc_trim is not None:
        _malloc_trim(0)


# ------------------------------------------------------------------------------------------------
# bars
# ------------------------------------------------------------------------------------------------

def aggregate_all_hours(df: pl.DataFrame, minutes: int) -> pl.DataFrame:
    """All-hours bars of `minutes` length anchored to 18:00 NY, from 1-minute bars or from bars of
    any length that divides `minutes`. Keeps the columns the repo's bar frames use (bar_open_ts,
    open..volume, session_date_ny, is_regular_session, price_adjustment, timeframe).
    is_regular_session = every source bar is a day-session bar."""
    ny = pl.col("bar_open_ts").dt.convert_time_zone("America/New_York")
    ny_min = ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)
    off = ((ny_min - SESSION_ANCHOR_MIN) % 1440) % minutes
    g = (df.sort("bar_open_ts")
         .with_columns((pl.col("bar_open_ts") - pl.duration(minutes=1) * off).alias("_b"))
         .group_by("_b", maintain_order=True)
         .agg(pl.col("open").first(), pl.col("high").max(), pl.col("low").min(), pl.col("close").last(),
              pl.col("volume").sum(), pl.col("session_date_ny").first(),
              pl.col("is_regular_session").all(), pl.col("price_adjustment").last())
         .rename({"_b": "bar_open_ts"})
         .sort("bar_open_ts"))
    tf = next((k for k, v in AGG_INTERVAL_MINUTES.items() if v == minutes), f"{minutes}min")
    return g.with_columns(pl.lit(tf).alias("timeframe"))


class _Arrays:
    """numpy view of one all-hours bar frame. ts / avail: int64 us UTC (open / nominal close)."""

    def __init__(self, df: pl.DataFrame, minutes: int) -> None:
        self.minutes = minutes
        self.n = df.height
        self.o = df["open"].to_numpy().astype(float)
        self.h = df["high"].to_numpy().astype(float)
        self.l = df["low"].to_numpy().astype(float)
        self.c = df["close"].to_numpy().astype(float)
        self.ts = df["bar_open_ts"].dt.epoch("us").to_numpy()
        self.avail = self.ts + minutes * _US_PER_MIN
        ny = df["bar_open_ts"].dt.convert_time_zone("America/New_York")
        self.tod = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)).to_numpy().astype(np.int64)
        self.session = df["session_date_ny"].to_numpy().astype("datetime64[D]")
        self.is_rth = df["is_regular_session"].to_numpy().astype(bool)
        self.price_adj = df["price_adjustment"].to_numpy().astype(float)


def align_htf(entry_avail: np.ndarray, htf_avail: np.ndarray, values: np.ndarray) -> np.ndarray:
    """Per entry bar: the value of the latest higher-timeframe bar that had CLOSED when the entry
    bar closed (htf close <= entry close). NaN if none."""
    idx = np.searchsorted(htf_avail, entry_avail, side="right") - 1
    out = np.full(len(entry_avail), np.nan)
    ok = idx >= 0
    out[ok] = values[idx[ok]]
    return out


class THData:
    """One symbol's all-hours entry bars plus the day-session view the shared mark-to-market,
    metrics and random-entry code read (ts, open..close, session_date, day_end_idx, days, ...).
    Indicators and signals are cached, so the configs sharing them don't recompute."""

    def __init__(self, bars: pl.DataFrame) -> None:
        df = bars.sort("bar_open_ts")
        self._df = df
        self.tf_minutes = self._bar_minutes(df)
        self.A = A = _Arrays(df, self.tf_minutes)
        N = A.n
        # next bar of the same session is a day-session bar = a decision here can fill there
        nx = np.minimum(np.arange(N) + 1, max(N - 1, 0))
        self.fill_ok = (np.arange(N) + 1 < N) & A.is_rth[nx] & (A.session[nx] == A.session)
        # last day-session bar of each session (all-hours index), per all-hours bar
        self.last_rth = A.is_rth & ~self.fill_ok
        rth = np.flatnonzero(A.is_rth)
        self.rth_ah = rth                                   # day-session bar -> all-hours index
        self.pos_of = np.full(N, -1, dtype=np.int64)        # all-hours index -> day-session index
        self.pos_of[rth] = np.arange(len(rth))
        # ---- day-session view (shared code) ----
        self.n = len(rth)
        self.open, self.high, self.low, self.close = A.o[rth], A.h[rth], A.l[rth], A.c[rth]
        self.price_adj = A.price_adj[rth]
        rdf = df[rth.tolist()] if len(rth) else df.head(0)
        self.ts = rdf["bar_open_ts"].to_list()
        self.bar_open = rdf["bar_open_ts"].to_numpy()
        self.session_date = A.session[rth]
        self.tod = A.tod[rth]
        if self.n:
            change = np.flatnonzero(self.session_date[1:] != self.session_date[:-1])
            self.day_end_idx = np.append(change, self.n - 1)
            self.day_start_idx = np.concatenate([[0], change + 1])
        else:
            self.day_end_idx = self.day_start_idx = np.array([], dtype=int)
        self.days = self.session_date[self.day_end_idx]
        self.sess = np.zeros(self.n, dtype=np.int64)
        if self.n:
            self.sess[self.day_start_idx[1:]] = 1
            self.sess = np.cumsum(self.sess)
        self.sess_start = self.day_start_idx[self.sess] if self.n else np.array([], dtype=int)
        self.sess_end = self.day_end_idx[self.sess] if self.n else np.array([], dtype=int)
        self.is_last = np.arange(self.n) == self.sess_end
        # ---- per all-hours bar: minutes from its session's open / to its session's close ----
        self.from_open = np.full(N, -10**6, dtype=np.int64)
        self.to_close = np.full(N, -10**6, dtype=np.int64)
        self.sess_last_ah = np.full(N, -1, dtype=np.int64)  # all-hours index of the session's last RTH bar
        if self.n:
            open_tod = self.tod[self.sess_start]
            close_tod = self.tod[self.sess_end] + self.tf_minutes
            self.from_open[rth] = self.tod - open_tod
            self.to_close[rth] = close_tod - self.tod
            self.sess_last_ah[rth] = rth[self.sess_end]
        self._cache: dict = {}
        self._signals: dict = {}
        self._htf: dict[int, _Arrays] = {}

    @staticmethod
    def _bar_minutes(df: pl.DataFrame) -> int:
        if "timeframe" in df.columns and df.height and df["timeframe"][0] in AGG_INTERVAL_MINUTES:
            return AGG_INTERVAL_MINUTES[df["timeframe"][0]]
        d = np.diff(df["bar_open_ts"].dt.epoch("us").to_numpy()) // _US_PER_MIN
        d = d[d > 0]
        return int(d.min()) if len(d) else 1

    def cached(self, key, fn):
        """Bounded LRU: the grid reuses a few dozen indicator settings, but the jittered perturbations
        (Donchian slope, Chandelier multiple) are one-off keys that would otherwise pile up per worker."""
        c = self._cache
        if key in c:
            c[key] = c.pop(key)          # mark as most recent
            return c[key]
        v = c[key] = fn()
        while len(c) > INDICATOR_LRU:
            del c[next(iter(c))]
        return v

    def htf(self, minutes: int) -> _Arrays:
        """All-hours bars of `minutes` (a multiple of the entry bar size), built from the entry bars."""
        if minutes == self.tf_minutes:
            return self.A
        if minutes % self.tf_minutes:
            raise ValueError(f"{minutes}m bars cannot be built from {self.tf_minutes}m bars")
        if minutes not in self._htf:
            self._htf[minutes] = _Arrays(aggregate_all_hours(self._df, minutes), minutes)
        return self._htf[minutes]


# ------------------------------------------------------------------------------------------------
# params and signals
# ------------------------------------------------------------------------------------------------

@dataclass(frozen=True)
class THParams:
    """Free-valued strategy parameters (the config class restricts values to the grid lattice).
    The fields after `stop_atr` are the video's fixed settings; the stage-4 local test moves some."""

    symbol: str
    timeframe: str
    legs: str                  # both / twoway / donchian
    tw_direction: str          # both / long
    rsi_filter: str            # tl / off
    ce_mult: float
    tw_cutoff: int             # minutes after the session open
    dn_length: int
    dn_trend: str              # on / off
    dn_exit: str               # orig / mid
    stop_atr: float | None
    sat_pivot: int = 5
    sat_cross_bars: int = 3
    sat_max_lines: int = 2
    pivot_tie: str = "left_strict"
    rsi_tf: int = 60
    rsi_len: int = 14
    rsi_prd: int = 10
    rsi_ppnum: int = 10
    ce_atr_len: int = 22
    ce_lookback: int = 22
    dn_slope: float = 0.03
    dn_ema_fast: int = 38
    dn_ema_slow: int = 62
    dn_trend_tf: int = 15
    dn_ema_long: int = 200
    dn_last_entry: int = DN_LAST_ENTRY_MINUTES

    @classmethod
    def from_config(cls, cfg) -> "THParams":
        return cls(cfg.symbol, cfg.timeframe, cfg.legs, cfg.tw_direction, cfg.rsi_filter, float(cfg.ce_mult),
                   int(cfg.tw_cutoff), int(cfg.dn_length), cfg.dn_trend, cfg.dn_exit, cfg.stop_atr_value,
                   sat_pivot=int(getattr(cfg, "sat_pivot", 5)))

    @property
    def uses_twoway(self) -> bool:
        return self.legs in ("both", TWOWAY)

    @property
    def uses_donchian(self) -> bool:
        return self.legs in ("both", DONCHIAN)


def as_params(cfg) -> THParams:
    return cfg if isinstance(cfg, THParams) else THParams.from_config(cfg)


@dataclass
class Signals:
    dn_long: np.ndarray        # Donchian entry decision (all filters and the window)
    tw_long: np.ndarray        # Two-Way long decision
    tw_short: np.ndarray       # Two-Way short decision
    tw_exit_long: np.ndarray   # Chandelier flips to short at bar j
    tw_exit_short: np.ndarray  # Chandelier flips to long at bar j
    dn_exit: np.ndarray
    atr: np.ndarray            # ATR(14) of the entry bars (stop distance)


def _sat(data: THData, p: THParams) -> dict:
    A = data.A
    sp = ind.SATParams(pivot_strength=p.sat_pivot, candles_for_cross=p.sat_cross_bars,
                       max_resistance_lines=p.sat_max_lines, max_support_lines=p.sat_max_lines, tie=p.pivot_tie)
    # Only decisions that can fill in a day session are evaluated (the rebuild is stateless).
    def _run():
        r = ind.sat_alerts(A.o, A.h, A.l, A.c, data.fill_ok, sp)
        out = {k: r[k] for k in ("res_cross_close", "sup_cross_close")}
        del r
        _trim()
        return out
    return data.cached(("sat", sp), _run)


def signals(data: THData, p: THParams) -> Signals:
    key = ("signals", p.legs, p.tw_direction, p.rsi_filter, p.ce_mult, p.tw_cutoff, p.dn_length, p.dn_trend,
           p.dn_exit, p.sat_pivot, p.sat_cross_bars, p.sat_max_lines, p.pivot_tie, p.rsi_tf, p.rsi_len, p.rsi_prd,
           p.rsi_ppnum, p.ce_atr_len, p.ce_lookback, p.dn_slope, p.dn_ema_fast, p.dn_ema_slow, p.dn_trend_tf,
           p.dn_ema_long, p.dn_last_entry)
    # Signal sets are kept in a small LRU (one per config family; the grid's stop axis is innermost,
    # so neighbouring jobs share one); indicator caches below them are kept for the data's lifetime.
    lru = data._signals
    if key in lru:
        lru[key] = lru.pop(key)
        return lru[key]
    out = _build_signals(data, p)
    lru[key] = out
    while len(lru) > SIGNAL_LRU:
        lru.pop(next(iter(lru)))
    return out


def _build_signals(data: THData, p: THParams) -> Signals:
    A = data.A
    N = A.n
    nx = np.minimum(np.arange(N) + 1, max(N - 1, 0))
    f_open, f_close = data.from_open[nx], data.to_close[nx]
    zeros = np.zeros(N, bool)
    def _ce():   # keep only what the signals use (memory: many multiples are cached per worker)
        r = ind.chandelier(A.h, A.l, A.c, atr_len=p.ce_atr_len, lookback=p.ce_lookback, mult=p.ce_mult)
        return {"dir": r["dir"].astype(np.int8), "buy": r["buy"].astype(bool), "sell": r["sell"].astype(bool)}
    ce = data.cached(("ce", p.ce_atr_len, p.ce_lookback, p.ce_mult), _ce)

    # --- Two-Way ---
    if p.uses_twoway:
        sat = _sat(data, p)
        lr, sr = sat["res_cross_close"], sat["sup_cross_close"]
        tl, ts = lr & ~sr, sr & ~lr                       # both alerts on one bar: skipped
        if p.rsi_filter == "tl":
            H = data.htf(p.rsi_tf)
            st = data.cached(("rsitl", p.rsi_tf, p.rsi_len, p.rsi_prd, p.rsi_ppnum, p.pivot_tie),
                             lambda: ind.rsi_trendline_signal(pine.rsi(H.c, p.rsi_len), prd=p.rsi_prd,
                                                              ppnum=p.rsi_ppnum, tie=p.pivot_tie)["state"]
                             .astype(float))
            a = align_htf(A.avail, H.avail, st)
            tl, ts = tl & (a == 1), ts & (a == -1)
        elif p.rsi_filter != "off":
            raise ValueError(f"Unknown rsi_filter {p.rsi_filter!r}")
        tl, ts = tl & (ce["dir"] == 1), ts & (ce["dir"] == -1)
        if p.tw_direction == "long":
            ts = zeros
        elif p.tw_direction != "both":
            raise ValueError(f"Unknown tw_direction {p.tw_direction!r}")
        win = data.fill_ok & (f_open >= 0) & (f_open < p.tw_cutoff)
        tl, ts = tl & win, ts & win
    else:
        tl = ts = zeros

    # --- Donchian ---
    def _dt():   # keep only the three event arrays the signals use
        r = ind.donchian_trendline(A.h, A.l, A.c, length=p.dn_length, slope_mult=p.dn_slope)
        return {k: r[k].astype(bool) for k in ("long_entry", "x_lower", "x_mid")}
    dt = data.cached(("dtl", p.dn_length, p.dn_slope), _dt)
    if p.uses_donchian:
        dl = dt["long_entry"].copy()
        if p.dn_trend == "on":
            T = data.htf(p.dn_trend_tf)
            up = data.cached(("trend", p.dn_trend_tf, p.dn_ema_fast, p.dn_ema_slow),
                             lambda: (pine.ema(T.c, p.dn_ema_fast) > pine.ema(T.c, p.dn_ema_slow)).astype(float))
            dl &= align_htf(A.avail, T.avail, up) == 1
        elif p.dn_trend != "off":
            raise ValueError(f"Unknown dn_trend {p.dn_trend!r}")
        e200 = data.cached(("ema", p.dn_ema_long), lambda: pine.ema(A.c, p.dn_ema_long))
        with np.errstate(invalid="ignore"):
            dl &= A.c > e200
        dl &= data.fill_ok & (f_open >= 0) & (f_close > p.dn_last_entry)
    else:
        dl = zeros
    if p.dn_exit == "orig":
        dx = dt["x_lower"] | dt["x_mid"]
    elif p.dn_exit == "mid":
        dx = dt["x_mid"]
    else:
        raise ValueError(f"Unknown dn_exit {p.dn_exit!r}")
    atr = data.cached(("atr", ATR_STOP_PERIOD), lambda: pine.atr(A.h, A.l, A.c, ATR_STOP_PERIOD))
    return Signals(dn_long=dl, tw_long=tl, tw_short=ts, tw_exit_long=ce["sell"], tw_exit_short=ce["buy"],
                   dn_exit=dx, atr=atr)


# ------------------------------------------------------------------------------------------------
# simulation
# ------------------------------------------------------------------------------------------------

@dataclass
class SimResult:
    """Trades plus the bar indices needed for mark-to-market and integrity checks. `side` is +1 / -1;
    quantities are positive (contracts x multiplier). entry_idx / exit_idx are day-session indices,
    signal_idx / entry_ah / exit_ah all-hours indices."""

    trades: list
    equity_curve: list
    signal_idx: np.ndarray
    entry_idx: np.ndarray
    exit_idx: np.ndarray
    quantity: np.ndarray
    entry_px: np.ndarray
    exit_px: np.ndarray
    entry_commission: np.ndarray
    realized_pnl: np.ndarray
    forced_close: np.ndarray
    exit_reason: np.ndarray
    stop_level: np.ndarray
    entry_base: np.ndarray
    side: np.ndarray
    setup: np.ndarray          # "twoway" / "donchian"
    entry_ah: np.ndarray
    exit_ah: np.ndarray
    stressed: bool = False


def exit_plan(data: THData, sig: Signals, setup: str, d: int, e: int, stop: float) -> tuple[int, str, float]:
    """(exit bar, reason, raw exit price before slippage) of a position filled at bar e's open."""
    A = data.A
    L = int(data.sess_last_ah[e])
    X = sig.dn_exit if setup == DONCHIAN else (sig.tw_exit_long if d > 0 else sig.tw_exit_short)
    hits = np.flatnonzero(X[e:L])                    # exit decisions on bars e..L-1 (L flattens instead)
    j0 = e + int(hits[0]) if len(hits) else None
    last_held = j0 if j0 is not None else L
    if math.isfinite(stop):
        seg = A.l[e:last_held + 1] <= stop if d > 0 else A.h[e:last_held + 1] >= stop
        if seg.any():
            s = e + int(np.argmax(seg))
            return s, STOP_EXIT, (min(A.o[s], stop) if d > 0 else max(A.o[s], stop))
    if j0 is not None:
        return j0 + 1, SIGNAL_EXIT, A.o[j0 + 1]
    return L, (FORCED if L == A.n - 1 else EOD_EXIT), A.c[L]


def simulate_th(
    data: THData,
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
    cand = np.flatnonzero(sig.dn_long | sig.tw_long | sig.tw_short)
    rows: list[tuple] = []
    equity = starting_equity
    pos = 0
    while pos < len(cand):
        k = int(cand[pos])
        if sig.dn_long[k]:
            setup, d = DONCHIAN, 1
        else:
            setup, d = TWOWAY, (1 if sig.tw_long[k] else -1)
        if rng is not None and rng.random() < missed_entry_frac:
            pos += 1
            continue
        e = k + 1 + entry_delay_bars
        if e >= N or not A.is_rth[e] or A.session[e] != A.session[k + 1] or data.last_rth[e] and entry_delay_bars:
            pos += 1
            continue
        base = A.o[e]
        fill_px = costs.fill(base, "buy" if d > 0 else "sell")
        stop = float("nan")
        if p.stop_atr is not None:
            a = sig.atr[k]
            if not (math.isfinite(a) and a > 0):
                pos += 1
                continue
            stop = base - d * p.stop_atr * a
        qty = costs.size(equity, fill_px, fill_px - A.price_adj[e])
        if qty <= 0:
            pos += 1
            continue
        x, why, raw = exit_plan(data, sig, setup, d, e, stop)
        exit_px = costs.fill(raw, "sell" if d > 0 else "buy", stop=why == STOP_EXIT)
        com = costs.commission(qty)
        realized = d * (exit_px - fill_px) * qty - 2 * com
        rows.append((k, int(data.pos_of[e]), int(data.pos_of[x]), qty, fill_px, exit_px, com, realized,
                     why == FORCED, why, stop, base, d, setup, e, x))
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


def with_values(p: THParams, **kw) -> THParams:
    return replace(p, **kw)
