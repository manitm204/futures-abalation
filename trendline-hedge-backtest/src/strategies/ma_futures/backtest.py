"""Compact bar-based backtester for the moving-average crossover on futures (5min/15min RTH bars).

Indicators run over the RTH bar series across sessions (like ATR and the EMAs in the other
families), so a long MA reaches back into earlier sessions:
    fast, slow = MA(fast_length), MA(slow_length) of closes, both EMA (alpha 2/(n+1), seeded with
                 the first close, defined from bar n-1 on) or both SMA (mean of the last n closes);
    regime_k   = +1 if fast_k > slow_k, -1 if fast_k < slow_k, 0 if equal; undefined while either
                 MA is NaN.
A run is a maximal stretch of bars with the same regime. A run with regime +1 / -1 is ARMED when it
started with a cross: the bar before its first bar had a defined regime (runs that start during
warm-up are never traded). A stop-out disarms the run (and a missed entry under execution stress).

Entry decision at bar k's close (while flat): k is in an armed run whose side the direction allows
(long: +1 only; short: -1 only; both: +1 and -1), ADX(14)[k] >= min_adx (if on),
|fast_k - slow_k| >= min_sep_atr x ATR(14)[k] (v2 separation filter, if on), and
    session mode   : k is not within 30 minutes of the session's last close, unless k IS the
                     session's last bar (that decision fills at the next session's first open);
    overnight mode : any bar.
The decision is the FIRST such bar at or after the bar the previous trade frees (see below). It fills
at bar e = k + 1 + delay's open with market slippage; in session mode e must be in bar k+1's session.

Exits (audited by src/experiments/ma_integrity.py):
  * cross: at the close of the first bar j >= e whose regime is not the trade's side, exit at bar
    j+1's OPEN (market slippage). With direction = both the opposite run's decision is that same
    bar j, so the reverse trade enters at the same open (stop and reverse);
  * stop (optional): entry open -/+ stop_atr x ATR(14)[e-1] (the ATR known before the fill), live
    intrabar from the entry bar through bar j; a touch exits at the worse of the bar's open and the
    stop with stop slippage. A gap through the stop at a session open fills at that open;
  * session mode: everything still open is closed at the session's last bar CLOSE (market slippage),
    including a cross on that last bar. The run stays armed, so the next session re-enters at its
    first open if the regime held at the last close;
  * overnight mode: no session exit; positions are marked to market at each session close;
  * a position still open at the data's last bar closes at its close and is flagged forced.
After a cross exit the next decision may be bar j (fills at the exit open); after a stop or a session
close at bar x the next decision may be bar x itself (fills at bar x+1's open).

Sizing, fills and costs are the futures families' own: as many whole contracts as equity covers at
full contract value (no leverage), $2.50 per contract per side, 1 tick of slippage per side.
Back-adjusted prices are used throughout, so a position held across a roll earns the continuous
series' move; no extra roll cost is charged (overnight mode only; rolls happen outside RTH).
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
import polars as pl

from src.data.aggregation import AGG_INTERVAL_MINUTES
from src.engine.events import EquityPoint, ExitReason, Fill, Trade
from src.features.adx import wilder_adx
from src.features.atr import wilder_atr
from src.strategies.ma_futures.config import ADX_PERIOD, ATR_PERIOD, LAST_ENTRY_CUTOFF_MINUTES
from src.strategies.mean_reversion.backtest import CostModel, scale_variable_costs  # noqa: F401  (re-export)
from src.utils.config_models import ExecutionConfig

CROSS_EXIT, EOD_EXIT, STOP_EXIT, FORCED = "cross_exit", "eod_exit", "stop_exit", "forced_close"
UNDEF = 9  # regime code while an MA is still warming up


class MAData:
    """Per-(symbol, timeframe) arrays with session structure; MAs, regimes, runs, ATR and ADX are
    cached so the thousands of configs sharing them don't recompute. Exposes the attributes the
    daily mark-to-market code needs (ts, open..close, session_date, day_end_idx, days)."""

    def __init__(self, bars: pl.DataFrame) -> None:
        df = bars.sort("bar_open_ts")
        self.ts = df["bar_open_ts"].to_list()
        self.open = df["open"].to_numpy().astype(float)
        self.high = df["high"].to_numpy().astype(float)
        self.low = df["low"].to_numpy().astype(float)
        self.close = df["close"].to_numpy().astype(float)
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
        self._df = df
        self._cache: dict[tuple, object] = {}

    @staticmethod
    def _bar_minutes(df: pl.DataFrame) -> int:
        if "timeframe" in df.columns and df.height and df["timeframe"][0] in AGG_INTERVAL_MINUTES:
            return AGG_INTERVAL_MINUTES[df["timeframe"][0]]
        d = np.diff(df["bar_open_ts"].to_numpy()).astype("timedelta64[m]").astype(np.int64)
        d = d[d > 0]
        return int(d.min()) if len(d) else 1

    def _get(self, key: tuple, fn):
        if key not in self._cache:
            self._cache[key] = fn()
        return self._cache[key]

    def atr(self, period: int = ATR_PERIOD) -> np.ndarray:
        return self._get(("atr", period), lambda: wilder_atr(self._df, period=period)["atr"]
                         .fill_null(np.nan).to_numpy().astype(float))

    def adx(self, period: int = ADX_PERIOD) -> np.ndarray:
        return self._get(("adx", period), lambda: wilder_adx(self.high, self.low, self.close, period))

    def ma(self, kind: str, n: int) -> np.ndarray:
        def calc():
            s = pl.Series(self.close)
            if kind == "EMA":
                out = s.ewm_mean(span=n, adjust=False, min_samples=n)
            elif kind == "SMA":
                out = s.rolling_mean(window_size=n, min_samples=n)
            else:
                raise ValueError(f"Unknown ma_type {kind!r}")
            return out.fill_null(np.nan).to_numpy().astype(float)
        return self._get(("ma", kind, n), calc)

    def regime(self, kind: str, fast: int, slow: int) -> dict[str, np.ndarray]:
        """regime (+1/-1/0, UNDEF in warm-up), run id, run end index and armed flag per bar."""
        def calc():
            f, s = self.ma(kind, fast), self.ma(kind, slow)
            ok = np.isfinite(f) & np.isfinite(s)
            r = np.where(ok, np.sign(np.where(ok, f - s, 0.0)), UNDEF).astype(np.int64)
            new = np.ones(self.n, dtype=bool)
            new[1:] = r[1:] != r[:-1]
            run_id = np.cumsum(new) - 1
            starts = np.flatnonzero(new)
            ends = np.append(starts[1:] - 1, self.n - 1)
            prev_def = np.zeros(len(starts), dtype=bool)
            prev_def[starts > 0] = r[starts[starts > 0] - 1] != UNDEF
            armed_run = prev_def & ((r[starts] == 1) | (r[starts] == -1))
            return {"r": r, "run_id": run_id, "run_end": ends[run_id], "armed": armed_run[run_id]}
        return self._get(("regime", kind, fast, slow), calc)


@dataclass(frozen=True)
class MAParams:
    """Free-valued strategy parameters (the config class restricts values to the grid lattice)."""

    symbol: str
    timeframe: str
    ma_type: str
    fast_length: int
    slow_length: int
    direction: str
    hold: str
    stop_atr: float | None     # None = no stop
    min_adx: float | None      # None = no ADX filter
    last_entry_cutoff: int = LAST_ENTRY_CUTOFF_MINUTES
    min_sep_atr: float | None = None   # v2: |fast - slow| >= min_sep_atr x ATR(14) at the decision bar

    @classmethod
    def from_config(cls, cfg) -> "MAParams":
        return cls(cfg.symbol, cfg.timeframe, cfg.ma_type, int(cfg.fast_length), int(cfg.slow_length),
                   cfg.direction, cfg.hold, cfg.stop_atr_value, cfg.min_adx_value,
                   min_sep_atr=getattr(cfg, "min_sep_value", None))


def as_params(cfg) -> MAParams:
    return cfg if isinstance(cfg, MAParams) else MAParams.from_config(cfg)


@dataclass
class SimResult:
    """Trades plus the bar indices needed for mark-to-market and integrity checks.
    `side` is +1 (long) / -1 (short); quantities are always positive."""

    trades: list[Trade]
    equity_curve: list[EquityPoint]
    signal_idx: np.ndarray     # decision bar
    entry_idx: np.ndarray
    exit_idx: np.ndarray
    quantity: np.ndarray
    entry_px: np.ndarray
    exit_px: np.ndarray
    entry_commission: np.ndarray
    realized_pnl: np.ndarray
    forced_close: np.ndarray
    exit_reason: np.ndarray    # CROSS_EXIT / EOD_EXIT / STOP_EXIT / FORCED
    stop_level: np.ndarray     # nan = no stop
    entry_base: np.ndarray     # entry open before slippage
    side: np.ndarray
    stressed: bool = False     # entry delay or missed entries were applied


def candidates(data: MAData, p: MAParams) -> tuple[np.ndarray, dict]:
    """Bars that may be an entry decision (armed run, side allowed, filters, timing)."""
    if p.direction not in ("long", "short", "both"):
        raise ValueError(f"Unknown direction {p.direction!r}")
    if p.hold not in ("session", "overnight"):
        raise ValueError(f"Unknown hold {p.hold!r}")
    if not p.fast_length < p.slow_length:
        raise ValueError("fast_length must be < slow_length")
    rg = data.regime(p.ma_type, p.fast_length, p.slow_length)
    r = rg["r"]
    side_ok = {"long": r == 1, "short": r == -1, "both": (r == 1) | (r == -1)}[p.direction]
    ok = rg["armed"] & side_ok
    if p.min_sep_atr is not None:
        with np.errstate(invalid="ignore"):
            gap = np.abs(data.ma(p.ma_type, p.fast_length) - data.ma(p.ma_type, p.slow_length))
            ok &= gap >= p.min_sep_atr * data.atr(ATR_PERIOD)  # NaN -> False
    if p.min_adx is not None:
        with np.errstate(invalid="ignore"):
            ok &= data.adx(ADX_PERIOD) >= p.min_adx  # NaN -> False
    if p.hold == "session":
        to_close = data.tod[data.sess_end] - data.tod
        ok &= data.is_last | (to_close >= p.last_entry_cutoff)
    return np.flatnonzero(ok), rg


def simulate_ma(
    data: MAData,
    cfg,
    *,
    exec_config: ExecutionConfig,
    starting_equity: float,
    entry_delay_bars: int = 0,
    missed_entry_frac: float = 0.0,
    stress_seed: int = 0,
) -> SimResult:
    """Execution-stress knobs (default off): `entry_delay_bars` fills every entry that many extra
    bars late (session mode: still in bar k+1's session, else skipped); `missed_entry_frac` drops that
    fraction of entries, and a missed entry disarms its run (the next trade needs a new cross)."""
    p = as_params(cfg)
    cand, rg = candidates(data, p)
    r, run_id, run_end = rg["r"], rg["run_id"], rg["run_end"]
    o, hi, lo, c, ts, n = data.open, data.high, data.low, data.close, data.ts, data.n
    costs = CostModel.for_symbol(exec_config, p.symbol)
    atr = data.atr(ATR_PERIOD)
    session = p.hold == "session"
    rng = np.random.default_rng(stress_seed) if missed_entry_frac > 0 else None

    trades: list[Trade] = []
    equity_curve: list[EquityPoint] = []
    rows: list[tuple] = []
    equity = starting_equity
    seq = 0
    dead_run = -1
    pos = 0
    while pos < len(cand):
        k = int(cand[pos])
        if run_id[k] == dead_run:
            pos = int(np.searchsorted(cand, run_end[k] + 1))
            continue
        if rng is not None and rng.random() < missed_entry_frac:
            dead_run = int(run_id[k])
            continue
        d = int(r[k])
        e = k + 1 + entry_delay_bars
        if e >= n or (session and data.sess[e] != data.sess[min(k + 1, n - 1)]):
            pos += 1
            continue
        base = o[e]
        fill_px = costs.fill(base, "buy" if d > 0 else "sell")
        stop = float("nan")
        if p.stop_atr is not None:
            a = atr[e - 1]
            if not math.isfinite(a) or a <= 0:
                pos += 1
                continue
            stop = base - d * p.stop_atr * a
        qty = costs.size(equity, fill_px, fill_px - data.price_adj[e])
        if qty <= 0:
            pos += 1
            continue
        # first bar j >= e whose regime is not d (the cross decision); n if none
        j0 = e if r[e] != d else int(run_end[e]) + 1
        L = int(data.sess_end[e]) if session else n - 1
        last = min(j0, L, n - 1)          # last bar whose intrabar path is held
        why = None
        if p.stop_atr is not None:
            seg = lo[e:last + 1] <= stop if d > 0 else hi[e:last + 1] >= stop
            if seg.any():
                x = e + int(np.argmax(seg))
                px = min(o[x], stop) if d > 0 else max(o[x], stop)
                exit_px, why = costs.fill(px, "sell" if d > 0 else "buy", stop=True), STOP_EXIT
        if why is None:
            if last == L and (session or L == n - 1) and not (j0 < L):
                x = L
                exit_px = costs.fill(c[x], "sell" if d > 0 else "buy")
                why = FORCED if x == n - 1 else EOD_EXIT
            else:  # cross at bar j0 < L (session) or j0 < n-1 (overnight): exit at the next open
                x = j0 + 1
                exit_px, why = costs.fill(o[x], "sell" if d > 0 else "buy"), CROSS_EXIT
        seq += 1
        side = "long" if d > 0 else "short"
        entry_fill = Fill(order_id=f"e{seq}", symbol=p.symbol, side=side, quantity=qty, fill_price=fill_px,
                          fill_ts=ts[e], commission=costs.commission(qty),
                          slippage_points=abs(fill_px - base), bar_open_ts=ts[e])
        exit_fill = Fill(order_id=f"x{seq}", symbol=p.symbol, side=side, quantity=qty, fill_price=exit_px,
                         fill_ts=ts[x], commission=costs.commission(qty), slippage_points=0.0,
                         bar_open_ts=ts[x])
        commissions = entry_fill.commission + exit_fill.commission
        realized = d * (exit_px - fill_px) * qty - commissions
        risk = d * (base - stop) if math.isfinite(stop) else float("nan")
        reason = {CROSS_EXIT: ExitReason.TIME_EXIT, EOD_EXIT: ExitReason.SESSION_EXIT, STOP_EXIT: ExitReason.STOP_LOSS,
                  FORCED: ExitReason.SESSION_EXIT}[why]
        trades.append(Trade(
            trade_id=f"t{seq}", config_id="", symbol=p.symbol, side=side, entry_order_id=entry_fill.order_id,
            entry_fill=entry_fill, quantity=qty, stop_price=None if math.isnan(stop) else stop,
            target_price=None, exit_fill=exit_fill, exit_reason=reason, realized_pnl=realized,
            realized_r=realized / (risk * qty) if risk and math.isfinite(risk) and risk > 0 else None,
            commission_total=commissions, holding_bars=x - e,
        ))
        rows.append((k, e, x, qty, fill_px, exit_px, entry_fill.commission, realized, why == FORCED, why,
                     stop, base, d))
        equity += realized
        equity_curve.append(EquityPoint(ts=ts[x], cash=equity, position_value=0.0, equity=equity))
        if why == FORCED:
            break
        if why == STOP_EXIT:
            dead_run = int(run_id[k]) if r[x] == d and run_id[x] == run_id[k] else dead_run
        free_from = x - 1 if why == CROSS_EXIT else x
        pos = int(np.searchsorted(cand, free_from))

    cols = list(zip(*rows)) if rows else [()] * 13
    f, i64 = (lambda a: np.asarray(a, dtype=float)), (lambda a: np.asarray(a, dtype=np.int64))
    return SimResult(
        trades=trades, equity_curve=equity_curve,
        signal_idx=i64(cols[0]), entry_idx=i64(cols[1]), exit_idx=i64(cols[2]),
        quantity=f(cols[3]), entry_px=f(cols[4]), exit_px=f(cols[5]), entry_commission=f(cols[6]),
        realized_pnl=f(cols[7]), forced_close=np.asarray(cols[8], dtype=bool),
        exit_reason=np.asarray(cols[9], dtype=object), stop_level=f(cols[10]), entry_base=f(cols[11]),
        side=i64(cols[12]), stressed=bool(entry_delay_bars or missed_entry_frac),
    )
