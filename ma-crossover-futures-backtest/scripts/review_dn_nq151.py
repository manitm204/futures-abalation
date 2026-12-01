"""In-depth review of NQ 15m #151 (cfg_a669c45087b299cf09f7) across dev, val and holdout.

Reads the holdout (already inspected by final-test on 2026-11-29), so it needs
--confirm-holdout-access, and the access is logged to the ledger as `review_151`.

Sections:
  1. independent re-implementation (plain Python loop, own ATR/EMA/channels/volume) vs the backtester
  2. trade anatomy per window (sides, exits, time of day, gap-open breakouts, per-contract points)
  3. calendar years + NQ itself
  4. filter ablation (drop / change one rule at a time)
  5. neighbourhood: 3,000 nearby parameter sets
  6. cost and execution stress
  7. transfer to ES, YM, RTY
  8. statistics: trade t-stat, block-bootstrap Sharpe CI, concentration, monthly hit rate, drawdown length
Output: runs/funnel/dn_nq_v1_15m/review_151/review.json
"""

from __future__ import annotations

import itertools
import json
import math
from dataclasses import replace
from datetime import date
from pathlib import Path

import numpy as np
import typer

from scripts.run_dn_funnel import _frames, _params, _select_space, _sha
from src.analysis.daily_performance import daily_equity, window_metrics
from src.experiments.data_access import authorize_holdout_access
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.experiments.funnel_prep import _metric_kwargs
from src.strategies.donchian_futures.backtest import CostModel, DNData, simulate_donchian
from src.strategies.mean_reversion.backtest import scale_variable_costs
from src.utils.serialization import atomic_write_json

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "runs" / "funnel" / "dn_nq_v1_15m"
CID = "cfg_a669c45087b299cf09f7"
app = typer.Typer(add_completion=False)


def _f(x):
    return None if x is None or (isinstance(x, float) and not math.isfinite(x)) else float(x)


# ---------------------------------------------------------------------------- independent re-implementation

def reimplement(d: DNData, p, cm: CostModel, eq0: float, ec) -> list[tuple]:
    """Plain-Python version written from the README rules, sharing only the data arrays and the
    cost model's fill/size/commission arithmetic."""
    o, h, l, c, v = (list(map(float, a)) for a in (d.open, d.high, d.low, d.close, d.volume))
    n = len(c)
    # Wilder ATR(14): TR from bar 1, seed = mean of TR[1..14] at bar 14
    tr = [None] + [max(h[i] - l[i], abs(h[i] - c[i - 1]), abs(l[i] - c[i - 1])) for i in range(1, n)]
    atr = [math.nan] * n
    if n > 14:
        a = sum(tr[1:15]) / 14
        atr[14] = a
        for i in range(15, n):
            a = a + (tr[i] - a) / 14
            atr[i] = a
    ema = [math.nan] * n
    alpha, e = 2 / 201, None
    for i in range(n):
        e = c[i] if e is None else e + alpha * (c[i] - e)
        if i >= 199:
            ema[i] = e
    N, M = p.channel_lookback, p.exit_lookback

    def prior_max(x, w, i):
        return max(x[i - w:i]) if i >= w else math.nan

    def prior_min(x, w, i):
        return min(x[i - w:i]) if i >= w else math.nan

    def beyond(i, side):
        if i < N or not math.isfinite(atr[i]):
            return False
        if side > 0:
            return c[i] > prior_max(h, N, i) + p.buffer_atr * atr[i]
        return c[i] < prior_min(l, N, i) - p.buffer_atr * atr[i]

    sess, s_start, s_end = d.sess, d.sess_start, d.sess_end
    bar_min = d.tod  # bar-open minutes ET
    trades, equity, free_from = [], eq0, 0
    for k in range(n):
        if k < free_from:
            continue
        for side in (1, -1):
            if side < 0 and p.direction == "long":
                continue
            if not (beyond(k, side) and not beyond(k - 1, side)):
                continue
            if not (math.isfinite(ema[k]) and (c[k] > ema[k] if side > 0 else c[k] < ema[k])):
                continue
            so = o[s_start[k]]
            if not (c[k] > so if side > 0 else c[k] < so):
                continue
            if k < 20 or not v[k] >= p.vol_mult * (sum(v[k - 20:k]) / 20):
                continue
            L = int(s_end[k])
            if k == L or bar_min[L] - bar_min[k] < 30:
                continue
            e = k + 1
            base = o[e]
            fill = cm.fill(base, "buy" if side > 0 else "sell")
            stop = base - side * p.stop_atr * atr[e - 1]
            qty = cm.size(equity, fill, fill - d.price_adj[e])
            if qty <= 0:
                continue
            for j in range(e, L + 1):
                lvl = stop
                t = prior_min(l, M, j) if side > 0 else prior_max(h, M, j)
                if math.isfinite(t) and (t > lvl if side > 0 else t < lvl):
                    lvl = t
                if (side > 0 and l[j] <= lvl) or (side < 0 and h[j] >= lvl):
                    px = cm.fill(min(o[j], lvl) if side > 0 else max(o[j], lvl), "sell" if side > 0 else "buy",
                                 stop=True)
                    break
                if j == L:
                    px = cm.fill(c[j], "sell" if side > 0 else "buy")
                    break
            pnl = side * (px - fill) * qty - 2 * cm.commission(qty)
            equity += pnl
            trades.append((k, e, j, side, qty, fill, px, pnl))
            free_from = j
            break
    return trades


# ---------------------------------------------------------------------------- helpers

def metrics(sim, d, eq0, mk, s, e):
    m, r = window_metrics(sim, d, daily_equity(sim, d, eq0), start=s, end=e, starting_equity=eq0, **mk)
    return m, r


def pick(m):
    return {k: _f(m.get(k)) for k in ("sharpe", "profit_factor", "net_return", "max_drawdown", "win_rate",
                                      "n_completed_trades", "exposure")}


def trade_table(sim, d, cm, s, e):
    s64, e64 = np.datetime64(s, "D"), np.datetime64(e, "D")
    sd = d.session_date[sim.entry_idx]
    w = (sd >= s64) & (sd <= e64) & ~sim.forced_close
    contracts = sim.quantity[w] / cm.multiplier
    pts = sim.side[w] * (sim.exit_px[w] - sim.entry_px[w])  # per contract after slippage, before commission
    usd = sim.realized_pnl[w]
    k = sim.signal_idx[w]
    return {"w": w, "pts": pts, "usd": usd, "side": sim.side[w], "why": sim.exit_reason[w], "k": k,
            "contracts": contracts, "hold": sim.exit_idx[w] - sim.entry_idx[w] + 1,
            "first_bar": k == d.sess_start[k], "close_tod": d.close_tod[k],
            "month": sd[w].astype("datetime64[M]")}


def pf(x):
    g, b = x[x > 0].sum(), -x[x < 0].sum()
    return _f(g / b) if b > 0 else None


def anatomy(t):
    pts, usd = t["pts"], t["usd"]
    out = {"n": int(len(pts)), "pf_usd": pf(usd), "win_rate": _f(np.mean(usd > 0)) if len(usd) else None,
           "avg_win_pts": _f(pts[pts > 0].mean()) if (pts > 0).any() else None,
           "avg_loss_pts": _f(pts[pts <= 0].mean()) if (pts <= 0).any() else None,
           "mean_pts": _f(pts.mean()) if len(pts) else None, "median_hold_bars": _f(np.median(t["hold"])) if len(pts) else None,
           "mean_contracts": _f(t["contracts"].mean()) if len(pts) else None, "net_usd": _f(usd.sum())}
    out["by_side"] = {nm: {"n": int((t["side"] == s).sum()), "net_usd": _f(usd[t["side"] == s].sum()),
                           "pf": pf(usd[t["side"] == s]), "mean_pts": _f(pts[t["side"] == s].mean()) if (t["side"] == s).any() else None}
                      for nm, s in (("long", 1), ("short", -1))}
    out["by_exit"] = {r: {"n": int((t["why"] == r).sum()), "net_usd": _f(usd[t["why"] == r].sum()),
                          "mean_pts": _f(pts[t["why"] == r].mean()) if (t["why"] == r).any() else None}
                      for r in ("stop_exit", "trail_exit", "eod_exit")}
    buckets = [("09:45 (first bar)", 0, 585), ("10:00-11:00", 585, 660), ("11:00-13:00", 660, 780),
               ("13:00-15:30", 780, 931)]
    out["by_time"] = {nm: {"n": int(((t["close_tod"] > a) & (t["close_tod"] <= b)).sum()),
                           "net_usd": _f(usd[(t["close_tod"] > a) & (t["close_tod"] <= b)].sum()),
                           "pf": pf(usd[(t["close_tod"] > a) & (t["close_tod"] <= b)])}
                      for nm, a, b in buckets}
    fb = t["first_bar"]
    out["gap_open_breakouts"] = {"n": int(fb.sum()), "net_usd": _f(usd[fb].sum()), "pf": pf(usd[fb]),
                                 "rest_net_usd": _f(usd[~fb].sum()), "rest_pf": pf(usd[~fb])}
    srt = np.sort(usd)[::-1]
    tot = usd.sum()
    out["concentration"] = {"top5_share": _f(srt[:5].sum() / tot) if tot > 0 else None,
                            "net_without_top5": _f(srt[5:].sum()),
                            "net_without_top5pct": _f(srt[max(1, int(0.05 * len(srt))):].sum())}
    if len(usd) > 2:
        out["trade_t_stat"] = _f(usd.mean() / (usd.std(ddof=1) / math.sqrt(len(usd))))
    months = {}
    for m_, u in zip(t["month"], usd):
        months[str(m_)] = months.get(str(m_), 0.0) + float(u)
    out["months_positive"] = _f(np.mean([x > 0 for x in months.values()])) if months else None
    out["n_months"] = len(months)
    return out


def block_bootstrap_sharpe(r, n=5000, block=20, seed=7):
    r = np.asarray(r)
    if len(r) < block * 2:
        return None
    rng = np.random.default_rng(seed)
    nb = math.ceil(len(r) / block)
    out = np.empty(n)
    for i in range(n):
        st = rng.integers(0, len(r) - block, nb)
        x = np.concatenate([r[s:s + block] for s in st])[:len(r)]
        out[i] = x.mean() / x.std(ddof=1) * math.sqrt(252) if x.std() > 0 else 0
    return {"p05": _f(np.quantile(out, 0.05)), "p50": _f(np.median(out)), "p95": _f(np.quantile(out, 0.95)),
            "prob_le_0": _f(np.mean(out <= 0))}


def dd_length(r):
    eq = np.cumprod(1 + np.asarray(r))
    peak, longest, cur = eq[0], 0, 0
    for x in eq:
        if x >= peak:
            peak, cur = x, 0
        else:
            cur += 1
            longest = max(longest, cur)
    return longest


def nq_returns(d, s, e):
    """Daily close-to-close return of the instrument (back-adjusted points over raw price)."""
    end = d.day_end_idx
    days = d.days
    c, raw = d.close[end], d.close[end] - d.price_adj[end]
    r = np.diff(c) / raw[:-1]
    m = (days[1:] >= np.datetime64(s, "D")) & (days[1:] <= np.datetime64(e, "D"))
    r = r[m]
    return {"return": _f(np.prod(1 + r) - 1), "sharpe": _f(r.mean() / r.std(ddof=1) * math.sqrt(252)) if len(r) > 2 else None}


# ---------------------------------------------------------------------------- main

@app.command()
def main(config: Path = typer.Option(ROOT / "configs/funnel/dn_funnel_nq_v1_15m.yaml"),
         confirm_holdout_access: bool = typer.Option(False, "--confirm-holdout-access")) -> None:
    man_path = EXP / "selection_manifest_151.json"
    sel = json.loads(man_path.read_text())
    auth = authorize_holdout_access(manifest_sha256=_sha(sel), confirm=confirm_holdout_access, command="review_151")
    fcfg = load_funnel_config(config)
    _select_space(fcfg)
    ec = load_execution_config(fcfg)
    eq0, mk = ec.starting_equity, _metric_kwargs(fcfg)
    prm = sel["candidates"][0]["params"]
    P = _params(prm)
    out: dict = {"config_id": CID, "params": prm}

    def load(sym):
        fr, info = _frames(fcfg, sym, "holdout", command="review_151", experiment_id=sel["experiment_id"],
                           authorization=auth)
        return DNData(fr[f"{sym}|15min"]), info

    d, info = load("NQ")
    last = date.fromisoformat(str(d.days[-1]))
    W = {"dev": (fcfg.data.development.start, fcfg.data.development.end),
         "val": (fcfg.data.validation.start, fcfg.data.validation.end),
         "holdout": (fcfg.data.holdout.start, last),
         "all": (fcfg.data.development.start, last)}
    out["windows"] = {k: [str(a), str(b)] for k, (a, b) in W.items()}
    out["data_access"] = info
    cm = CostModel.for_symbol(ec, "NQ")

    def run(p, data=d, e_=ec, **kw):
        return simulate_donchian(data, p, exec_config=e_, starting_equity=eq0, **kw)

    def score(sim, data=d, wins=("dev", "val", "holdout")):
        return {w: pick(metrics(sim, data, eq0, mk, *W[w])[0]) for w in wins}

    base = run(P)
    # --- 1. independent re-implementation
    mine = reimplement(d, P, cm, eq0, ec)
    theirs = list(zip(base.signal_idx, base.entry_idx, base.exit_idx, base.side, base.quantity, base.entry_px,
                      base.exit_px, base.realized_pnl))
    n_eq = min(len(mine), len(theirs))
    first_diff = next((i for i in range(n_eq) if any(abs(float(a) - float(b)) > 1e-6
                                                       for a, b in zip(mine[i], theirs[i]))), None)
    out["reimplementation"] = {"n_backtester": len(theirs), "n_independent": len(mine),
                               "identical": first_diff is None and len(mine) == len(theirs),
                               "first_difference": first_diff}
    typer.echo(f"[1] re-implementation: {len(mine)} vs {len(theirs)} trades, identical={out['reimplementation']['identical']}")

    # --- 2/8. anatomy, stats
    out["windows_metrics"] = {}
    out["anatomy"], out["stats"] = {}, {}
    for w, (s, e) in W.items():
        m, r = metrics(base, d, eq0, mk, s, e)
        out["windows_metrics"][w] = pick(m)
        out["anatomy"][w] = anatomy(trade_table(base, d, cm, s, e))
        out["stats"][w] = {"bootstrap_sharpe": block_bootstrap_sharpe(r), "longest_dd_days": dd_length(r),
                           "nq": nq_returns(d, s, e)}
    typer.echo("[2] anatomy done")

    # --- 3. calendar years
    out["years"] = {}
    for y in range(W["all"][0].year, last.year + 1):
        s, e = date(y, 1, 1), min(date(y, 12, 31), last)
        m, _ = metrics(base, d, eq0, mk, s, e)
        out["years"][y] = {**pick(m), "nq": nq_returns(d, s, e)}

    # --- 4. ablation
    abl = {"base": P, "no EMA200": replace(P, trend_filter="none"), "no day bias": replace(P, day_bias="none"),
           "no volume filter": replace(P, vol_mult=None), "no trailing exit": replace(P, exit_lookback=None),
           "trail = channel (10)": replace(P, exit_lookback=10), "no buffer": replace(P, buffer_atr=0.0),
           "long only": replace(P, direction="long"), "short only": replace(P, direction="short"),
           "stop 3 ATR": replace(P, stop_atr=3.0), "stop at channel mid": replace(P, stop_atr=None),
           "+2R target": replace(P, target_r=2.0), "skip first 30 min": replace(P, entry_window="after_1000"),
           "1 trade/day": replace(P, max_trades_day=1),
           "no EMA, no day, no vol (bare breakout)": replace(P, trend_filter="none", day_bias="none", vol_mult=None)}
    out["ablation"] = {nm: score(run(p)) for nm, p in abl.items()}
    typer.echo("[4] ablation done")

    # --- 5. neighbourhood
    grid = list(itertools.product((6, 8, 10, 12, 14, 16), (3, 4, 5, 6, 7), (0.1, 0.2, 0.25, 0.3, 0.4),
                                  (1.0, 1.25, 1.5, 1.75, 2.0), (1.25, 1.5, 1.75, 2.0)))
    rows = []
    for N, M, b, st, vm in grid:
        sc = score(run(replace(P, channel_lookback=N, exit_lookback=M, buffer_atr=b, stop_atr=st, vol_mult=vm)))
        rows.append({"N": N, "M": M, "buffer": b, "stop": st, "vol": vm,
                     **{f"{w}_{k}": sc[w][k] for w in sc for k in ("sharpe", "profit_factor", "net_return")}})
    out["neighbourhood_rows"] = rows

    def summ(key):
        a = np.array([r_[key] if r_[key] is not None else np.nan for r_ in rows])
        return {"median": _f(np.nanmedian(a)), "p25": _f(np.nanquantile(a, .25)), "p75": _f(np.nanquantile(a, .75)),
                "frac_pos": _f(np.nanmean(a > 0))}
    out["neighbourhood"] = {w: summ(f"{w}_sharpe") for w in ("dev", "val", "holdout")}
    out["neighbourhood"]["n"] = len(rows)
    out["neighbourhood"]["by_axis"] = {
        ax: {str(v): {w: _f(np.nanmedian([r_[f"{w}_sharpe"] for r_ in rows if r_[ax] == v and r_[f"{w}_sharpe"] is not None]))
                      for w in ("dev", "val", "holdout")}
             for v in sorted({r_[ax] for r_ in rows})}
        for ax in ("N", "M", "buffer", "stop", "vol")}
    dv = np.array([r_["dev_sharpe"] or np.nan for r_ in rows])
    ho = np.array([r_["holdout_sharpe"] or np.nan for r_ in rows])
    ok = np.isfinite(dv) & np.isfinite(ho)
    out["neighbourhood"]["dev_vs_holdout_corr"] = _f(np.corrcoef(dv[ok], ho[ok])[0, 1])
    typer.echo("[5] neighbourhood done")

    # --- 6. cost & execution stress
    st_ = {}
    for x in (1.5, 2.0, 3.0, 5.0):
        st_[f"costs x{x}"] = score(run(P, e_=scale_variable_costs(ec, x)))
    st_["entry 1 bar late"] = score(run(P, entry_delay_bars=1))
    for sd in range(5):
        st_[f"miss 20% of entries (seed {sd})"] = score(run(P, missed_entry_frac=0.2, stress_seed=sd))
    out["stress"] = st_
    typer.echo("[6] stress done")

    # --- 7. transfer
    out["transfer"] = {}
    del d
    for sym in ("ES", "YM", "RTY"):
        dx, _ = load(sym)
        px = replace(P, symbol=sym)
        sim = run(px, data=dx)
        out["transfer"][sym] = {w: {**pick(metrics(sim, dx, eq0, mk, *W[w])[0]), "instrument": nq_returns(dx, *W[w])}
                                for w in ("dev", "val", "holdout")}
        del dx
    typer.echo("[7] transfer done")

    (EXP / "review_151").mkdir(exist_ok=True)
    atomic_write_json(EXP / "review_151" / "review.json", out)
    typer.echo(f"wrote {EXP / 'review_151' / 'review.json'}")


if __name__ == "__main__":
    app()
