"""Topstep-hours execution of the MA crossover's OVERNIGHT configs.

Topstep accounts trade Sun 18:00 - Fri 16:10 ET and must be flat 16:10-18:00. The user's rule
(2026-11-30): close at 16:00, and re-enter at 18:00 if the stop wasn't hit by then. Signals stay
exactly the researched ones (MAs, regimes, runs, ADX on day-session bars); only execution changes:

  * entry decided at an RTH bar k's close fills at bar k+1's open; a decision on the session's
    LAST bar fills at the 18:00 Globex open that evening (not the next 09:30 open);
  * within the day session the position is managed as in `simulate_ma` (cross back exits at the
    next bar's open, ATR stop live intrabar);
  * at the session's last close (16:00) every position is closed (market slippage). If the regime
    flipped on that close, or this is the data's last bar, the trade is over;
  * otherwise, if the stop was touched in the 16:00-17:00 post-close trading the trade is over
    (counted as stopped: the run is disarmed); else it is re-entered at the 18:00 open (same side,
    same stop level, re-sized to current equity, full costs again);
  * overnight (18:00-09:29) the stop is live on the 1-minute Globex bars; a touch exits at the worse
    of the bar's open and the stop (stop slippage) and disarms the run. Otherwise the position runs
    into the day session and the cycle repeats.

Each leg is its own trade record. Overnight legs are indexed to the next session's first RTH bar
(an entry at 18:00 or an overnight stop belongs to that CME trading day), so the shared daily
mark-to-market code scores them unchanged. A session with no Globex bars before it (rare data gaps)
falls back to the 09:30 open.
"""

from __future__ import annotations

import math

import numpy as np
import polars as pl

from src.strategies.ma_futures.backtest import (
    ATR_PERIOD,
    CROSS_EXIT,
    EOD_EXIT,
    FORCED,
    STOP_EXIT,
    CostModel,
    MAData,
    SimResult,
    as_params,
    candidates,
)
from src.utils.config_models import ExecutionConfig

OVERNIGHT_STOP = "overnight_stop"
POSTCLOSE_STOP = "postclose_stop"


class GlobexBars:
    """Non-RTH 1-minute bars grouped per CME session date: the overnight before the day session
    (18:00 the evening before .. 09:29) and the post-close trading (16:00 .. 17:00)."""

    def __init__(self, m1: pl.DataFrame) -> None:
        df = m1.filter(~pl.col("is_regular_session")).sort("bar_open_ts")
        ny = df["bar_open_ts_ny"]
        tod = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)).to_numpy()
        sd = df["session_date_ny"].to_numpy().astype("datetime64[D]")
        o, h, lo = (df[c].to_numpy().astype(float) for c in ("open", "high", "low"))
        ts = df["bar_open_ts"].dt.replace_time_zone(None).to_numpy()
        cal = ny.dt.date().to_numpy().astype("datetime64[D]")
        self.pre: dict[np.datetime64, tuple[np.ndarray, np.ndarray, np.ndarray]] = {}
        self.pre_ts: dict[np.datetime64, np.ndarray] = {}
        self.post: dict[np.datetime64, tuple[float, float]] = {}
        pre_mask = (cal < sd) | (tod < 9 * 60 + 30)            # 18:00 the evening before .. 09:29
        post_mask = (cal == sd) & (tod >= 16 * 60)              # 16:00 .. 17:00 same day
        for mask, kind in ((pre_mask, "pre"), (post_mask, "post")):
            idx = np.flatnonzero(mask)
            if not len(idx):
                continue
            cut = np.flatnonzero(sd[idx][1:] != sd[idx][:-1]) + 1
            for part in np.split(idx, cut):
                key = sd[part[0]]
                if kind == "pre":
                    self.pre[key] = (o[part], h[part], lo[part])
                    self.pre_ts[key] = ts[part]
                else:
                    self.post[key] = (float(h[part].max()), float(lo[part].min()))


def simulate_ma_topstep(data: MAData, gx: GlobexBars, cfg, *, exec_config: ExecutionConfig,
                        starting_equity: float) -> SimResult:
    p = as_params(cfg)
    if p.hold != "overnight":
        raise ValueError("Topstep execution applies to overnight configs only")
    cand, rg = candidates(data, p)
    r, run_id, run_end = rg["r"], rg["run_id"], rg["run_end"]
    o, hi, lo, c, n = data.open, data.high, data.low, data.close, data.n
    costs = CostModel.for_symbol(exec_config, p.symbol)
    atr = data.atr(ATR_PERIOD)
    sd = data.session_date
    rows: list[tuple] = []
    times: list[tuple] = []          # (entry time, exit time), UTC, true clock times
    bo = np.asarray(data.bar_open).astype("datetime64[ns]")
    bar = np.timedelta64(int(data.tf_minutes), "m")
    t_in = None
    equity = starting_equity
    dead_run = -1
    pos = 0

    def leg(k, e_idx, x_idx, qty, fpx, xpx, why, stop, base, d, t_out=None):
        nonlocal equity
        times.append((t_in, t_out))
        com = costs.commission(qty)
        realized = d * (xpx - fpx) * qty - 2 * com
        equity += realized
        rows.append((k, e_idx, x_idx, qty, fpx, xpx, com, realized, why == FORCED, why, stop, base, d))

    while pos < len(cand):
        k = int(cand[pos])
        if run_id[k] == dead_run:
            pos = int(np.searchsorted(cand, run_end[k] + 1))
            continue
        d = int(r[k])
        if k + 1 >= n:
            break
        stop = float("nan")
        if p.stop_atr is not None:
            a = atr[k]
            if not math.isfinite(a) or a <= 0:
                pos += 1
                continue
        # ---- first fill: next RTH open, or 18:00 that evening after a last-bar decision
        e = k + 1
        overnight_first = bool(data.is_last[k]) and sd[e] in gx.pre
        base = gx.pre[sd[e]][0][0] if overnight_first else o[e]
        t_in = gx.pre_ts[sd[e]][0] if overnight_first else bo[e]
        if p.stop_atr is not None:
            stop = base - d * p.stop_atr * atr[k]
        fpx = costs.fill(base, "buy" if d > 0 else "sell")
        qty = costs.size(equity, fpx, fpx - data.price_adj[e])
        if qty <= 0:
            pos += 1
            continue
        in_overnight = overnight_first
        free_from, stopped = None, False
        while True:
            if in_overnight:  # leg opened at 18:00 (fpx/base set); scan the overnight for the stop
                oo, hh, ll = gx.pre[sd[e]]
                if p.stop_atr is not None:
                    hit = ll <= stop if d > 0 else hh >= stop
                    if hit.any():
                        i = int(np.argmax(hit))
                        px = min(oo[i], stop) if d > 0 else max(oo[i], stop)
                        leg(k, e, e, qty, fpx, costs.fill(px, "sell" if d > 0 else "buy", stop=True),
                            OVERNIGHT_STOP, stop, base, d, gx.pre_ts[sd[e]][i] + np.timedelta64(1, "m"))
                        stopped, free_from = True, e
                        break
                in_overnight = False      # carry into the day session from bar e (its open is not a fill)
            L = int(data.sess_end[e])
            j0 = e if r[e] != d else int(run_end[e]) + 1
            last = min(j0, L)
            if p.stop_atr is not None:
                seg = lo[e:last + 1] <= stop if d > 0 else hi[e:last + 1] >= stop
                if seg.any():
                    x = e + int(np.argmax(seg))
                    px = min(o[x], stop) if d > 0 else max(o[x], stop)
                    leg(k, e, x, qty, fpx, costs.fill(px, "sell" if d > 0 else "buy", stop=True), STOP_EXIT, stop, base, d,
                        bo[x] + bar)
                    stopped, free_from = True, x
                    break
            if j0 < L:
                x = j0 + 1
                leg(k, e, x, qty, fpx, costs.fill(o[x], "sell" if d > 0 else "buy"), CROSS_EXIT, stop, base, d, bo[x])
                free_from = x - 1
                break
            # flat at the 16:00 close
            leg(k, e, L, qty, fpx, costs.fill(c[L], "sell" if d > 0 else "buy"),
                FORCED if L == n - 1 else EOD_EXIT, stop, base, d, bo[L] + bar)
            if L == n - 1 or j0 == L:
                free_from = L if L < n - 1 else None
                break
            if p.stop_atr is not None and sd[L] in gx.post:
                ph, pl_ = gx.post[sd[L]]
                if (d > 0 and pl_ <= stop) or (d < 0 and ph >= stop):
                    rows[-1] = rows[-1][:9] + (POSTCLOSE_STOP,) + rows[-1][10:]
                    stopped, free_from = True, L
                    break
            # re-enter at 18:00 (or the next 09:30 open if the session has no Globex bars)
            e = L + 1
            if sd[e] in gx.pre:
                base_leg = gx.pre[sd[e]][0][0]
                t_in = gx.pre_ts[sd[e]][0]
                in_overnight = True
            else:
                base_leg = o[e]
                t_in = bo[e]
            fpx = costs.fill(base_leg, "buy" if d > 0 else "sell")
            qty = costs.size(equity, fpx, fpx - data.price_adj[e])
            if qty <= 0:
                free_from = L
                break
            base = base_leg
        if rows and rows[-1][8]:
            break
        if stopped:
            dead_run = int(run_id[k])
        if free_from is None:
            break
        pos = int(np.searchsorted(cand, free_from))

    cols = list(zip(*rows)) if rows else [()] * 13
    f, i64 = (lambda a: np.asarray(a, dtype=float)), (lambda a: np.asarray(a, dtype=np.int64))
    res = SimResult(
        trades=[], equity_curve=[],
        signal_idx=i64(cols[0]), entry_idx=i64(cols[1]), exit_idx=i64(cols[2]),
        quantity=f(cols[3]), entry_px=f(cols[4]), exit_px=f(cols[5]), entry_commission=f(cols[6]),
        realized_pnl=f(cols[7]), forced_close=np.asarray(cols[8], dtype=bool),
        exit_reason=np.asarray(cols[9], dtype=object), stop_level=f(cols[10]), entry_base=f(cols[11]),
        side=i64(cols[12]),
    )
    res.entry_time = np.asarray([t[0] for t in times], dtype="datetime64[ns]")
    res.exit_time = np.asarray([t[1] for t in times], dtype="datetime64[ns]")
    return res
