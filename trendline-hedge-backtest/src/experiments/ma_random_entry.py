"""Random-entry null model for the MA crossover's OVERNIGHT configs.

The session-mode configs use the noise band's random intraday trader
(src/experiments/nb_random_entry.py: trades inside one session, closed by its last bar). Overnight
configs hold across sessions, so their null model is the same idea without the session wall: random
non-overlapping trades anywhere in the window's RTH bar sequence, lengths drawn from the configs'
own trades (in bars, so a long trade spans sessions and carries the overnight gaps), long with the
configs' long share. A trade on bars e..e+L-1 enters at bar e's open and exits at bar e+L-1's open
(like a cross exit), or at the window's last close. Same fills, costs and sizing; scored by the same
daily mark-to-market code.
"""

from __future__ import annotations

from datetime import date

import numpy as np

from src.experiments.nb_random_entry import _draw_lengths, place_intraday
from src.strategies.ma_futures.backtest import CROSS_EXIT, EOD_EXIT, CostModel, MAData, SimResult
from src.utils.config_models import ExecutionConfig


def simulate_random_span(data: MAData, symbol: str, *, exec_config: ExecutionConfig, starting_equity: float,
                         window_start: date, window_end: date, exposure: float, length_pool: np.ndarray,
                         p_long: float, rng: np.random.Generator) -> SimResult:
    s64, e64 = np.datetime64(window_start, "D"), np.datetime64(window_end, "D")
    inwin = np.flatnonzero((data.session_date >= s64) & (data.session_date <= e64))
    rows = []
    if len(inwin):
        a, b = int(inwin[0]), int(inwin[-1])
        total = b - a + 1
        costs = CostModel.for_symbol(exec_config, symbol)
        pool = np.asarray(length_pool)
        pool = pool[pool <= total]
        lengths = _draw_lengths(exposure * float(total), pool, rng) if len(pool) else []
        trades = sorted((a + st, L) for _, st, L in place_intraday(np.array([total]), lengths, rng, max_tries=200))
        sides = np.where(rng.random(len(trades)) < p_long, 1, -1)
        equity = starting_equity
        for (e, L), d in zip(trades, sides):
            x = e + L - 1
            last = x == b
            entry_px = costs.fill(data.open[e], "buy" if d > 0 else "sell")
            qty = costs.size(equity, entry_px, entry_px - data.price_adj[e])
            if qty <= 0:
                continue
            exit_px = costs.fill(data.close[x] if last else data.open[x], "sell" if d > 0 else "buy")
            com = costs.commission(qty)
            realized = d * (exit_px - entry_px) * qty - 2 * com
            equity += realized
            rows.append((e - 1, e, x, qty, entry_px, exit_px, com, realized, EOD_EXIT if last else CROSS_EXIT,
                         float(data.open[e]), int(d)))
    cols = list(zip(*rows)) if rows else [()] * 11
    k = len(rows)
    f, i64 = (lambda v: np.asarray(v, dtype=float)), (lambda v: np.asarray(v, dtype=np.int64))
    return SimResult(trades=[], equity_curve=[], signal_idx=i64(cols[0]), entry_idx=i64(cols[1]),
                     exit_idx=i64(cols[2]), quantity=f(cols[3]), entry_px=f(cols[4]), exit_px=f(cols[5]),
                     entry_commission=f(cols[6]), realized_pnl=f(cols[7]), forced_close=np.zeros(k, dtype=bool),
                     exit_reason=np.asarray(cols[8], dtype=object), stop_level=np.full(k, np.nan),
                     entry_base=f(cols[9]), side=i64(cols[10]))
