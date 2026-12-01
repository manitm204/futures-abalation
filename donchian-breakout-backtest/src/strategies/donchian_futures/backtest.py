"""Compact bar-based backtester for the intraday Donchian channel breakout on futures (5min/15min).

Channel, decided from data through bar k only (indicators run over the RTH bar series across
sessions, like ATR and the EMA in the other families, so a long channel reaches back into
earlier sessions and the overnight gap sits between two of its bars):
    upper_N[k] = max(high[k-N .. k-1])      lower_N[k] = min(low[k-N .. k-1])
    long breakout at k : close_k > upper_N[k] + buffer_atr x ATR(14)[k]
                         and NOT close_{k-1} > upper_N[k-1] + buffer_atr x ATR(14)[k-1]
    short breakout     : the mirror image on lower_N.
Only the first close beyond the channel counts, so a position stopped out while price is still
beyond the channel is not re-entered until price comes back inside and breaks out again.

Filters, all known at the decision bar k's close:
    direction        long / both
    trend_filter     ema200: close_k > EMA(200)[k] for a long, < for a short
    day_bias         with_day: close_k > the session's first open for a long, < for a short
    entry_window     after_1000: bar k closes at or after 10:00 ET; skip_30: at or after the session's first
                     bar open + 30 minutes (v2)
    vol_filter       x: volume_k >= x * mean(volume[k-20 .. k-1])
    max_trades_day   1: no decision once a trade has been entered this session
    no decision on the session's last bar or less than 30 minutes before the session's last close;
    no decision while a position is open (a decision on the exit bar itself is allowed: it fills
    at the next bar's open, after the exit).

Execution (audited by src/experiments/dn_integrity.py):
  * the entry fills at bar e = k + 1 + delay's OPEN with market slippage; e must be in k's session;
  * stop: base -/+ stop_atr x ATR(14)[e-1] (the last ATR known before the fill), or the channel
    midpoint (upper_N[k] + lower_N[k]) / 2 for `mid`. base = the open before slippage;
    R = d x (base - stop) must be > 0, else the decision is skipped;
  * trailing exit channel (exit_ratio): at bar j the protective level is the tighter of the stop
    and the lowest low (long) / highest high (short) of bars j-M .. j-1, M = floor(N x ratio);
  * target (optional): base + d x target_r x R, filled at the better of the bar's open and the
    target, market slippage;
  * the protective level and the target are live intrabar from the entry bar (the fill is at
    that bar's open). A bar that touches both counts as the protective exit (conservative).
    A protective exit fills at the worse of the bar's open and the level, stop slippage;
  * session-close exit at the session's last bar CLOSE with market slippage; nothing is held
    overnight;
  * every fill pays adverse slippage + commission; sizing is the mean-reversion funnel's (as many
    whole contracts as equity covers at full contract value, no leverage);
  * a position closed on the data's final bar by the session-close rule is flagged forced (the
    session may be cut short by the data end) and is not a completed trade.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
import polars as pl

from src.data.aggregation import AGG_INTERVAL_MINUTES
from src.engine.events import EquityPoint, ExitReason, Fill, Trade
from src.features.atr import wilder_atr
from src.strategies.donchian_futures.config import (
    ATR_PERIOD,
    ENTRY_WINDOW_SKIP,
    ENTRY_WINDOW_START,
    entry_window_floor,
    LAST_ENTRY_CUTOFF_MINUTES,
    VOL_AVG_BARS,
    trend_ema_span,
)
from src.strategies.mean_reversion.backtest import CostModel, scale_variable_costs  # noqa: F401  (re-export)
from src.utils.config_models import ExecutionConfig

TARGET_EXIT, EOD_EXIT, STOP_EXIT, TRAIL_EXIT, FORCED = (
    "target_exit", "eod_exit", "stop_exit", "trail_exit", "forced_close")


def _cacheable(x: float | None) -> bool:
    return x is None or round(x, 2) == x


class DNData:
    """Per-(symbol, timeframe) arrays. Session structure, indicators, channels and breakout
    flags are cached so the thousands of configs sharing them don't recompute. Exposes the
    attributes the daily mark-to-market code needs (ts, open..close, session_date, day_end_idx,
    days), like the mean-reversion data object."""

    def __init__(self, bars: pl.DataFrame) -> None:
        df = bars.sort("bar_open_ts")
        self.ts = df["bar_open_ts"].to_list()
        self.open = df["open"].to_numpy().astype(float)
        self.high = df["high"].to_numpy().astype(float)
        self.low = df["low"].to_numpy().astype(float)
        self.close = df["close"].to_numpy().astype(float)
        self.volume = (df["volume"].to_numpy().astype(float) if "volume" in df.columns
                       else np.ones(df.height))
        self.n = df.height
        self.price_adj = (df["price_adjustment"].to_numpy().astype(float) if "price_adjustment" in df.columns
                          else np.zeros(self.n))
        ny = (df["bar_open_ts_ny"] if "bar_open_ts_ny" in df.columns
              else df["bar_open_ts"].dt.convert_time_zone("America/New_York"))
        sd = df["session_date_ny"] if "session_date_ny" in df.columns else ny.dt.date()
        self.session_date = sd.to_numpy().astype("datetime64[D]")
        if self.n:
            change = np.flatnonzero(self.session_date[1:] != self.session_date[:-1])
            self.day_end_idx = np.append(change, self.n - 1)
            self.day_start_idx = np.concatenate([[0], change + 1])
        else:
            self.day_end_idx = self.day_start_idx = np.array([], dtype=int)
        self.days = self.session_date[self.day_end_idx]
        self.bar_open = df["bar_open_ts"].to_numpy()
        self.sess = np.zeros(self.n, dtype=np.int64)
        if self.n:
            self.sess[self.day_start_idx[1:]] = 1
            self.sess = np.cumsum(self.sess)
        self.sess_start = self.day_start_idx[self.sess] if self.n else np.array([], dtype=int)
        self.sess_end = self.day_end_idx[self.sess] if self.n else np.array([], dtype=int)
        self.is_last = np.arange(self.n) == self.sess_end
        self.tod = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)).to_numpy().astype(np.int64)
        self.tf_minutes = self._bar_minutes(df)
        self.close_tod = self.tod + self.tf_minutes  # bar close, minutes after midnight ET
        self.sess_open_px = self.open[self.sess_start] if self.n else np.array([], dtype=float)
        self._df = df
        self._cache: dict[tuple, object] = {}

    @staticmethod
    def _bar_minutes(df: pl.DataFrame) -> int:
        if "timeframe" in df.columns and df.height and df["timeframe"][0] in AGG_INTERVAL_MINUTES:
            return AGG_INTERVAL_MINUTES[df["timeframe"][0]]
        d = np.diff(df["bar_open_ts"].to_numpy()).astype("timedelta64[m]").astype(np.int64)
        d = d[d > 0]
        return int(d.min()) if len(d) else 1

    def _get(self, key: tuple, fn, *, cache: bool = True):
        if not cache:
            return fn()
        if key not in self._cache:
            self._cache[key] = fn()
        return self._cache[key]

    # --- indicators (causal; NaN during warm-up) ---------------------------------------------

    def atr(self, period: int = ATR_PERIOD) -> np.ndarray:
        return self._get(("atr", period), lambda: wilder_atr(self._df, period=period)["atr"]
                         .fill_null(np.nan).to_numpy().astype(float))

    def ema(self, span: int) -> np.ndarray:
        return self._get(("ema", span), lambda: pl.Series(self.close)
                         .ewm_mean(span=span, adjust=False, min_samples=span)
                         .fill_null(np.nan).to_numpy().astype(float))

    def upper(self, n: int) -> np.ndarray:
        """max(high) over the previous n bars (bar k excluded)."""
        return self._get(("upper", n), lambda: pl.Series(self.high)
                         .rolling_max(window_size=n, min_samples=n).shift(1)
                         .fill_null(np.nan).to_numpy().astype(float))

    def lower(self, n: int) -> np.ndarray:
        """min(low) over the previous n bars (bar k excluded)."""
        return self._get(("lower", n), lambda: pl.Series(self.low)
                         .rolling_min(window_size=n, min_samples=n).shift(1)
                         .fill_null(np.nan).to_numpy().astype(float))

    def vol_avg(self, n: int = VOL_AVG_BARS) -> np.ndarray:
        """mean(volume) over the previous n bars (bar k excluded)."""
        return self._get(("vol_avg", n), lambda: pl.Series(self.volume)
                         .rolling_mean(window_size=n, min_samples=n).shift(1)
                         .fill_null(np.nan).to_numpy().astype(float))

    def breakouts(self, n: int, buffer_atr: float) -> tuple[np.ndarray, np.ndarray]:
        """(long, short) first-close-beyond-the-channel flags per bar."""
        def calc():
            a = self.atr(ATR_PERIOD)
            with np.errstate(invalid="ignore"):
                up_thr = self.upper(n) + buffer_atr * a
                dn_thr = self.lower(n) - buffer_atr * a
                up = self.close > up_thr   # NaN -> False
                dn = self.close < dn_thr
            up_prev = np.concatenate([[False], up[:-1]])
            dn_prev = np.concatenate([[False], dn[:-1]])
            return up & ~up_prev, dn & ~dn_prev
        return self._get(("brk", n, round(buffer_atr, 9)), calc, cache=_cacheable(buffer_atr))


@dataclass(frozen=True)
class DNParams:
    """Free-valued strategy parameters (the config classes restrict values to the grid lattice).
    Used for off-grid perturbations; the backtester accepts either."""

    symbol: str
    timeframe: str
    channel_lookback: int
    exit_lookback: int | None   # None = no trailing exit channel
    buffer_atr: float
    stop_atr: float | None      # None = the channel midpoint
    target_r: float | None      # None = no profit target
    direction: str
    trend_filter: str
    day_bias: str
    entry_window: str
    vol_mult: float | None      # None = no volume filter
    max_trades_day: int         # 0 = no cap
    last_entry_cutoff: int = LAST_ENTRY_CUTOFF_MINUTES

    @classmethod
    def from_config(cls, cfg) -> "DNParams":
        return cls(cfg.symbol, cfg.timeframe, int(cfg.channel_lookback), cfg.exit_lookback,
                   float(cfg.buffer_atr), cfg.stop_atr_value, cfg.target_r_value, cfg.direction,
                   cfg.trend_filter, cfg.day_bias, cfg.entry_window, cfg.vol_mult_value,
                   int(cfg.max_trades_day))


def as_params(cfg) -> DNParams:
    return cfg if isinstance(cfg, DNParams) else DNParams.from_config(cfg)


@dataclass
class SimResult:
    """Trades plus the bar indices needed for mark-to-market and integrity checks.
    `side` is +1 (long) / -1 (short); quantities are always positive."""

    trades: list[Trade]
    equity_curve: list[EquityPoint]
    signal_idx: np.ndarray     # breakout (decision) bar
    entry_idx: np.ndarray
    exit_idx: np.ndarray
    quantity: np.ndarray
    entry_px: np.ndarray
    exit_px: np.ndarray
    entry_commission: np.ndarray
    realized_pnl: np.ndarray
    forced_close: np.ndarray
    exit_reason: np.ndarray    # TARGET_EXIT / EOD_EXIT / STOP_EXIT / TRAIL_EXIT / FORCED
    stop_level: np.ndarray     # the initial stop
    exit_level: np.ndarray     # protective level that triggered the exit (nan otherwise)
    target_level: np.ndarray   # nan = no target
    entry_base: np.ndarray     # entry price before slippage (the R anchor)
    side: np.ndarray


def decisions(data: DNData, p: DNParams) -> dict[str, np.ndarray]:
    """Every breakout bar k with its side (+1 / -1) and whether the per-bar filters allow a trade
    (`ok`). Position, daily-cap and missed-entry rules are applied by the simulator."""
    if p.direction not in ("long", "short", "both"):
        raise ValueError(f"Unknown direction {p.direction!r}")
    if p.day_bias not in ("none", "with_day"):
        raise ValueError(f"Unknown day_bias {p.day_bias!r}")
    if p.entry_window not in ENTRY_WINDOW_START and p.entry_window not in ENTRY_WINDOW_SKIP:
        raise ValueError(f"Unknown entry_window {p.entry_window!r}")
    span = trend_ema_span(p.trend_filter)
    up, dn = data.breakouts(p.channel_lookback, p.buffer_atr)
    if p.direction == "long":
        dn = np.zeros_like(dn)
    elif p.direction == "short":
        up = np.zeros_like(up)
    ks = np.flatnonzero(up | dn)
    side = np.where(up[ks], 1, -1).astype(np.int64)  # a bar can't close above upper and below lower
    c = data.close[ks]
    ok = np.ones(len(ks), dtype=bool)
    if span is not None:
        ema = data.ema(span)[ks]
        ok &= np.where(side > 0, c > ema, c < ema)  # NaN EMA -> False
    if p.day_bias == "with_day":
        so = data.sess_open_px[ks]
        ok &= np.where(side > 0, c > so, c < so)
    if p.vol_mult is not None:
        va = data.vol_avg(VOL_AVG_BARS)[ks]
        with np.errstate(invalid="ignore"):
            ok &= data.volume[ks] >= p.vol_mult * va  # NaN -> False
    ok &= data.close_tod[ks] >= entry_window_floor(p.entry_window, data.tod[data.sess_start[ks]])
    to_close = data.tod[data.sess_end[ks]] - data.tod[ks]
    ok &= ~data.is_last[ks] & (to_close >= p.last_entry_cutoff)
    return {"k": ks, "side": side, "ok": ok}


def simulate_donchian(
    data: DNData,
    cfg,
    *,
    exec_config: ExecutionConfig,
    starting_equity: float,
    entry_delay_bars: int = 0,
    missed_entry_frac: float = 0.0,
    stress_seed: int = 0,
) -> SimResult:
    """Execution-stress knobs (default off): `entry_delay_bars` fills the entry that many extra
    bars late at that bar's open (still within the session, else skipped); `missed_entry_frac`
    drops that fraction of the decisions that would have been traded (a missed breakout is not
    re-taken: the next decision needs a new breakout)."""
    p = as_params(cfg)
    st = decisions(data, p)
    o, hi, lo, c, ts, n = data.open, data.high, data.low, data.close, data.ts, data.n
    costs = CostModel.for_symbol(exec_config, p.symbol)
    atr = data.atr(ATR_PERIOD)
    upN, loN = data.upper(p.channel_lookback), data.lower(p.channel_lookback)
    M = p.exit_lookback
    tr_lo = data.lower(M) if M else None
    tr_hi = data.upper(M) if M else None
    rng = np.random.default_rng(stress_seed) if missed_entry_frac > 0 else None

    trades: list[Trade] = []
    equity_curve: list[EquityPoint] = []
    rows: list[tuple] = []
    equity = starting_equity
    seq = 0
    free_from = 0
    traded_sess = -1  # session of the last entry (daily cap)
    for i in np.flatnonzero(st["ok"]):
        k, d = int(st["k"][i]), int(st["side"][i])
        if k < free_from:
            continue
        if p.max_trades_day == 1 and data.sess[k] == traded_sess:
            continue
        if rng is not None and rng.random() < missed_entry_frac:
            continue
        e = k + 1 + entry_delay_bars
        if e >= n or e > data.sess_end[k]:
            continue
        base = o[e]
        fill_px = costs.fill(base, "buy" if d > 0 else "sell")
        if p.stop_atr is None:
            stop = 0.5 * (upN[k] + loN[k])
        else:
            a = atr[e - 1]
            if not math.isfinite(a) or a <= 0:
                continue
            stop = base - d * p.stop_atr * a
        if not math.isfinite(stop):
            continue
        risk = d * (base - stop)
        if not risk > 0:
            continue
        target = base + d * p.target_r * risk if p.target_r is not None else float("nan")
        qty = costs.size(equity, fill_px, fill_px - data.price_adj[e])
        if qty <= 0:
            continue
        seq += 1
        traded_sess = int(data.sess[k])
        L = int(data.sess_end[e])
        side = "long" if d > 0 else "short"
        x_action = "sell" if d > 0 else "buy"
        entry_fill = Fill(order_id=f"e{seq}", symbol=p.symbol, side=side, quantity=qty, fill_price=fill_px,
                          fill_ts=ts[e], commission=costs.commission(qty),
                          slippage_points=abs(fill_px - base), bar_open_ts=ts[e])
        why, lvl_hit = None, float("nan")
        for j in range(e, L + 1):
            lvl, trail = stop, False
            if M:
                t = tr_lo[j] if d > 0 else tr_hi[j]
                if math.isfinite(t) and (t > lvl if d > 0 else t < lvl):
                    lvl, trail = t, True
            if (d > 0 and lo[j] <= lvl) or (d < 0 and hi[j] >= lvl):
                px = min(o[j], lvl) if d > 0 else max(o[j], lvl)
                exit_px, why, lvl_hit = costs.fill(px, x_action, stop=True), (TRAIL_EXIT if trail else STOP_EXIT), lvl
                break
            if math.isfinite(target) and ((d > 0 and hi[j] >= target) or (d < 0 and lo[j] <= target)):
                px = max(o[j], target) if d > 0 else min(o[j], target)
                exit_px, why = costs.fill(px, x_action), TARGET_EXIT
                break
            if j == L:
                exit_px, why = costs.fill(c[j], x_action), (FORCED if j == n - 1 else EOD_EXIT)
                break
        x = j
        forced = why == FORCED
        exit_fill = Fill(order_id=f"x{seq}", symbol=p.symbol, side=side, quantity=qty, fill_price=exit_px,
                         fill_ts=ts[x], commission=costs.commission(qty), slippage_points=0.0,
                         bar_open_ts=ts[x])
        commissions = entry_fill.commission + exit_fill.commission
        realized = d * (exit_px - fill_px) * qty - commissions
        reason = {TARGET_EXIT: ExitReason.TAKE_PROFIT, EOD_EXIT: ExitReason.SESSION_EXIT,
                  STOP_EXIT: ExitReason.STOP_LOSS, TRAIL_EXIT: ExitReason.STOP_LOSS,
                  FORCED: ExitReason.SESSION_EXIT}[why]
        trades.append(Trade(
            trade_id=f"t{seq}", config_id="", symbol=p.symbol, side=side, entry_order_id=entry_fill.order_id,
            entry_fill=entry_fill, quantity=qty, stop_price=stop,
            target_price=None if math.isnan(target) else target,
            exit_fill=exit_fill, exit_reason=reason, realized_pnl=realized,
            realized_r=realized / (risk * qty), commission_total=commissions, holding_bars=x - e,
        ))
        rows.append((k, e, x, qty, fill_px, exit_px, entry_fill.commission, realized, forced, why, stop,
                     lvl_hit, target, base, d))
        equity += realized
        equity_curve.append(EquityPoint(ts=ts[x], cash=equity, position_value=0.0, equity=equity))
        if forced:
            break
        free_from = x

    cols = list(zip(*rows)) if rows else [()] * 15
    f, i64 = (lambda a: np.asarray(a, dtype=float)), (lambda a: np.asarray(a, dtype=np.int64))
    return SimResult(
        trades=trades, equity_curve=equity_curve,
        signal_idx=i64(cols[0]), entry_idx=i64(cols[1]), exit_idx=i64(cols[2]),
        quantity=f(cols[3]), entry_px=f(cols[4]), exit_px=f(cols[5]), entry_commission=f(cols[6]),
        realized_pnl=f(cols[7]), forced_close=np.asarray(cols[8], dtype=bool),
        exit_reason=np.asarray(cols[9], dtype=object), stop_level=f(cols[10]), exit_level=f(cols[11]),
        target_level=f(cols[12]), entry_base=f(cols[13]), side=i64(cols[14]),
    )
