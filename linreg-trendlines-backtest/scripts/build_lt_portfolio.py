"""Chosen Linreg & Trendlines strategies, individually and run together, vs random entries
(2018 .. validation end, or the holdout with --holdout).

The Linreg & Trendlines counterpart of ../trendline-hedge-backtest/scripts/build_th_portfolio.py: same
page ("portfolio" kind on the results site), same shared-account rules, same period switcher.
Differences:
  * the legs are the frozen picks in runs/funnel/<picks>/picks.json (written BEFORE any holdout
    access, with the acceptance rule), simulated with the Linreg & Trendlines backtester (all-hours
    indicators, day-session trading, long only);
  * the luck benchmark is the one the funnel used (src/experiments/nb_random_entry.py): random
    INTRADAY trades at the strategy's own time in market, with lengths drawn from its own trades and
    its own long share;
  * with --holdout, each pick is also scored at 1.5x costs and checked against the frozen acceptance
    rule; the verdicts are written next to picks.json (holdout_<stamp>.json) and shown on the page.

Uses data through the validation end only unless `--holdout --confirm-holdout-access`, which scores
the same strategies on the 2025+ holdout only (indicators still warm up on earlier data), checks the
run's config is unchanged since its selection manifest was frozen, goes through
`authorize_holdout_access` (ledgered as command `portfolio_holdout`), and writes `<key>_holdout.json`.

Usage:
  PYTHONPATH=. python scripts/build_lt_portfolio.py --picks runs/funnel/lt_nq_v1_picks/picks.json
  PYTHONPATH=. python scripts/build_lt_portfolio.py --picks runs/funnel/lt_nq_v1_picks/picks.json \
      --holdout --confirm-holdout-access
"""

from __future__ import annotations

import hashlib
import json
from datetime import date, datetime, timezone
from pathlib import Path

import numpy as np
import typer

from src.analysis.daily_performance import _drawdown, _sharpe, daily_equity
from src.data.aggregation import AGG_INTERVAL_MINUTES
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.experiments.funnel_prep import scale_variable_costs
from src.experiments.nb_random_entry import simulate_random_intraday
from src.experiments.shared_account import share_account
from src.strategies.linreg_trendlines.backtest import CostModel, LTData, SimResult, simulate_lt
from src.utils.serialization import atomic_write_json

PROJECT_ROOT = Path(__file__).resolve().parents[1]
SITE_ROOT = PROJECT_ROOT.parent / "futures-results"
app = typer.Typer(add_completion=False)
QS = (0.05, 0.10, 0.50, 0.90, 0.95)


def _occupancy(sim: SimResult, data: LTData) -> np.ndarray:
    """Day-session bars with an open position, counted entry bar through exit bar."""
    occ = np.zeros(data.n, dtype=bool)
    for a, b in zip(sim.entry_idx, sim.exit_idx):
        occ[a:b + 1] = True
    return occ


def _stats(eq: np.ndarray, pnl: np.ndarray, n_completed: int, in_mkt: float, ppy: int = 252) -> dict:
    """eq[0] = equity before the first window day, eq[1:] = each session close."""
    rets = eq[1:] / eq[:-1] - 1.0
    n = len(rets)
    sharpe, _ = _sharpe(rets, ppy, 0.0)
    dd, dd_days, _ = _drawdown(eq)
    wins, losses = pnl[pnl > 0], pnl[pnl < 0]
    return {"net_return": float(eq[-1] / eq[0] - 1), "cagr": float((eq[-1] / eq[0]) ** (ppy / n) - 1) if n else None,
            "sharpe": sharpe, "max_drawdown": float(dd), "max_dd_days": int(dd_days),
            "n_completed_trades": int(n_completed), "win_rate": float((pnl > 0).mean()) if len(pnl) else None,
            "profit_factor": float(wins.sum() / -losses.sum()) if len(losses) else None,
            "exposure": float(in_mkt), "vol": float(rets.std(ddof=1) * np.sqrt(ppy)) if n > 1 else None}


def _years(days: np.ndarray, eq: np.ndarray) -> dict:
    out, prev = {}, eq[0]
    years = days.astype("datetime64[Y]").astype(int) + 1970
    for y in np.unique(years):
        last = eq[1:][years == y][-1]
        out[str(y)] = float(last / prev - 1)
        prev = last
    return out


def _band(curves: np.ndarray) -> dict:
    """Per-day quantiles / mean of normalized random equity curves (rows = sims)."""
    out = {f"p{int(q * 100)}": np.round(np.quantile(curves, q, axis=0), 4).tolist() for q in QS}
    out["mean"] = np.round(curves.mean(axis=0), 4).tolist()
    return out


def _settings_text(p: dict) -> str:
    stop = "no stop" if p["stop"] == "none" else f"{float(p['stop']):g} × ATR(14) stop"
    ent = {"both": "regression or trendline break", "linreg": "regression break only",
           "trendline": "trendline break only"}[p["setups"]]
    lr = (f"{p['lr_length']}-bar channel, {float(p['lr_band']):g}σ band" if p["setups"] != "trendline" else "")
    tl = ({"both": "primary + secondary lines", "primary": "primary lines (25)", "secondary": "secondary lines (10)"}
          [p["tl_set"]] if p["setups"] != "linreg" else "")
    filt = ", ".join(x for x in ("VWAP filter" if p["vwap_filter"] == "on" else "",
                                 "15m Donchian filter" if p["dn_filter"] == "on" else "") if x) or "no filters"
    return (f"{p['timeframe'].replace('min', 'm')} bars, long only, {ent}"
            + "".join(f", {x}" for x in (lr, tl) if x)
            + f"; {filt}; Chandelier {float(p['ce_mult']):g} × ATR exit; {stop}")


def _notes(sym: str, holdout: bool, n_sims: int, n_legs: int, picks_rel: str, verdicts: list | None) -> dict:
    one = n_legs == 1
    them, were = ("this one", "was") if one else (f"these {n_legs}", "were")
    random = (f"{'It is' if one else 'Each is'} compared with {n_sims} random-entry runs at its own time in market: "
              "random intraday trades, never overlapping and closed by the session's last bar, with lengths drawn "
              "from that strategy's own trades and the same share of longs, paying the same costs.")
    picked = "This strategy was" if one else f"These {n_legs} were"
    val = (f"<b>Not a clean test.</b> {picked} picked from the v1 validation passers using their 2023–2024 results "
           "(Sharpe, profit factor, beats-luck) as well as 2018–2022 and the robustness checks (nudged settings, grid "
           "neighbours, cost break-even, transfer market), so 2023–2024 is in-sample for the choice. The untouched "
           "test is the 2025+ holdout tab.")
    verdict = ""
    if verdicts:
        verdict = " Acceptance rule, fixed in " + picks_rel + " before this run (each strategy alone: Sharpe ≥ 0.30, " \
                  "profit factor ≥ 1.10, drawdown no worse than −30%, still profitable at 1.5× costs): " + "; ".join(
                      f"{v['name']} <b>{'passed' if v['accepted'] else 'failed'}</b>"
                      + ("" if v["accepted"] else f" ({', '.join(v['failed'])})") for v in verdicts) + "."
    hold = (f"<b>First Linreg & Trendlines look at the {sym} holdout.</b> No Linreg & Trendlines version had been scored on "
            f"{sym} 2025 onward before this run, and only {them}, frozen beforehand in {picks_rel}, {were} run, so "
            f"there's no selection among holdout results. Other families (Trendline Hedge, noise band, Donchian, MA crossover "
            f"and more) were scored on {sym} 2025+ earlier, so the researcher has seen how that period treated intraday "
            "trend following." + verdict) if holdout else ""
    return {"random": random, "val": val, "holdout": hold, "unseen": "no Linreg & Trendlines research had seen"}


@app.command()
def main(
    picks: Path = typer.Option(..., exists=True, help="Frozen picks.json (written before any holdout access)"),
    n_sims: int = typer.Option(200, help="Random-entry runs per luck band"),
    key: str = typer.Option("linreg_trendlines_portfolio_v1"),
    label: str = typer.Option(""),
    market_name: str = typer.Option("E-mini Nasdaq-100"),
    holdout: bool = typer.Option(False, "--holdout", help="Score on the 2025+ holdout instead of 2018..validation end"),
    confirm_holdout_access: bool = typer.Option(False, "--confirm-holdout-access"),
    per_trade: float = typer.Option(0.75, help="Each trade's size as a share of the account balance"),
    cap: float = typer.Option(1.0, help="Most the open positions together may use, as a share of the balance"),
    runs_root: Path = typer.Option(PROJECT_ROOT / "runs" / "funnel"),
) -> None:
    from scripts.run_lt_funnel import _frames, _params, _select_space, _sha
    from src.experiments.data_access import authorize_holdout_access

    man = json.loads(picks.read_text())
    run_id = man["experiment_id"]
    cfg_path = PROJECT_ROOT / "configs" / "funnel" / f"lt_funnel_{run_id.removeprefix('lt_')}.yaml"
    fcfg = load_funnel_config(cfg_path)
    _select_space(fcfg)
    ec = load_execution_config(fcfg)
    sym = fcfg.symbol
    specs = [{"order": p["dev_order"], "name": f"#{p['dev_order']}", "cand": p, "params": _params(p["params"]),
              "tf": p["params"]["timeframe"]} for p in man["picks"]]
    tfs = sorted({sp["tf"] for sp in specs}, key=AGG_INTERVAL_MINUTES.get)
    label = label or f"Picks · v1 {' + '.join(sp['name'] for sp in specs)}"
    picks_rel = picks.resolve().relative_to(PROJECT_ROOT).as_posix()

    prior_access = None
    if holdout:
        sel = json.loads((runs_root / run_id / "selection_manifest.json").read_text())
        if fcfg.config_sha256() != sel["config_sha256"] or _sha(sel) != man["selection_manifest_sha256"]:
            raise typer.BadParameter(f"{run_id}: config or selection changed since the picks were frozen.")
        from src.experiments.data_access import DEFAULT_LEDGER, read_ledger
        prior_access = sum(e.get("phase") == "holdout" and e.get("symbol") == sym for e in read_ledger(DEFAULT_LEDGER))
        auth = authorize_holdout_access(
            manifest_sha256=hashlib.sha256((_sha(sel) + _sha(man)).encode()).hexdigest(),
            confirm=confirm_holdout_access, command="portfolio_holdout")
        frames, info = _frames(fcfg, sym, "holdout", command="portfolio_holdout", experiment_id=run_id,
                               authorization=auth)
        start, end = fcfg.data.holdout.start, date.fromisoformat(info["actual_last_session"])
        key, label = f"{key}_holdout", f"{label} · holdout"
    else:
        start, end = fcfg.data.development.start, fcfg.data.validation.end
        frames, info = _frames(fcfg, sym, "validation", command="portfolio", experiment_id=run_id)
    datas = {tf: LTData(frames[f"{sym}|{tf}"]) for tf in tfs}
    ref = datas[tfs[0]]
    for sp in specs:
        sp["data"] = datas[sp["tf"]]
    s64, e64 = np.datetime64(start, "D"), np.datetime64(end, "D")
    dmask = (ref.days >= s64) & (ref.days <= e64)
    days = ref.days[dmask]
    prior = np.flatnonzero(ref.days < s64)
    eq0 = ec.starting_equity
    share = eq0 / len(specs)
    costs = CostModel.for_symbol(ec, sym)

    dev_end = np.datetime64(fcfg.data.development.end, "D")
    n_dev = int((days <= dev_end).sum())
    periods = {"all": (0, len(days) - 1), "dev": (0, n_dev - 1), "val": (n_dev, len(days) - 1)}
    labels = {"all": f"{start.year}–{end.year}", "dev": f"Development {start.year}–{fcfg.data.development.end.year}",
              "val": f"Validation {fcfg.data.validation.start.year}–{end.year}"}
    if holdout:
        periods, labels = {"holdout": (0, len(days) - 1)}, {"holdout": f"Holdout {start.isoformat()} to {end.isoformat()}"}

    def bars_in(d, k):
        a, b = periods[k]
        return (d.session_date >= days[a]) & (d.session_date <= days[b])

    window = {tf: (d.session_date >= s64) & (d.session_date <= e64) for tf, d in datas.items()}
    pbar = {k: bars_in(ref, k) for k in periods}

    def daily(sim, data, equity):
        eq = daily_equity(sim, data, equity)
        e0 = float(eq[prior[-1]]) if len(prior) else equity
        return np.concatenate([[e0], eq[dmask]])

    def run(sp, equity, exec_config=ec):
        sim = simulate_lt(sp["data"], sp["params"], exec_config=exec_config, starting_equity=equity)
        return sim, daily(sim, sp["data"], equity)

    def rand(sp, exposure, equity, rng):
        sim = simulate_random_intraday(sp["data"], sym, exec_config=ec, starting_equity=equity,
                                       window_start=start, window_end=end, exposure=exposure,
                                       length_pool=sp["pool"], p_long=sp["p_long"], rng=rng)
        return sim, np.concatenate([[equity], daily_equity(sim, sp["data"], equity)[dmask]])

    ds = [sp["data"] for sp in specs]
    mins = [AGG_INTERVAL_MINUTES[sp["tf"]] for sp in specs]

    def account(sims):
        sa = share_account(sims, ds, costs, eq0, bar_minutes=mins, per_trade=per_trade, cap=cap)
        eq = eq0 + np.sum([daily_equity(sm, d, 0.0) for sm, d in zip(sa.sims, ds)], axis=0)
        e0 = float(eq[prior[-1]]) if len(prior) else eq0
        return sa, np.concatenate([[e0], eq[dmask]])

    ref_ts = np.asarray(ref.bar_open).astype("datetime64[m]")

    def _occ_on_ref(sm, d):
        """Occupancy on the finest (ref) bar grid: a ref bar counts when it lies inside an occupied bar of d
        (picks may mix 5m and 15m bars)."""
        occ = _occupancy(sm, d)
        if d is ref:
            return occ
        ts = np.asarray(d.bar_open).astype("datetime64[m]")
        i = np.searchsorted(ts, ref_ts, side="right") - 1
        ok = (i >= 0) & (ref_ts < ts[np.maximum(i, 0)] + np.timedelta64(int(d.tf_minutes), "m"))
        return ok & occ[np.maximum(i, 0)]

    def pstats(eq, pairs, k):
        a, b = periods[k]
        lo_d, hi_d = days[a], days[b]
        pnl, n_c = [], 0
        for sm, d in pairs:
            ent = d.session_date[sm.entry_idx] if len(sm.entry_idx) else np.array([], dtype="datetime64[D]")
            t = (ent >= lo_d) & (ent <= hi_d)
            pnl.append(sm.realized_pnl[t]); n_c += int((~sm.forced_close[t]).sum())
        occ = np.logical_or.reduce([_occ_on_ref(sm, d) for sm, d in pairs]) & pbar[k]
        return _stats(eq[a:b + 2], np.concatenate(pnl), n_c, occ.sum() / pbar[k].sum())

    def block(name, eq, pairs, rand_runs, extra=None):
        curves = np.array([q / q[0] for _, q in rand_runs])
        r_years = [_years(days, c) for c in curves]
        per = {}
        for k, (a, b) in periods.items():
            st = pstats(eq, pairs, k)
            rs = [pstats(q, rp, k) for rp, q in rand_runs]
            sh = np.array([x["sharpe"] if x["sharpe"] is not None else -np.inf for x in rs])
            rt = np.array([x["net_return"] for x in rs])
            seg = curves[:, a:b + 2] / curves[:, a:a + 1]
            per[k] = {"stats": st, "luck": {
                "band": _band(seg), "pct_sharpe": float(np.mean(sh < st["sharpe"])),
                "pct_return": float(np.mean(rt < st["net_return"])),
                "mean_stats": {m: float(np.mean([x[m] for x in rs if x[m] is not None]))
                               for m in ("net_return", "cagr", "sharpe", "max_drawdown", "n_completed_trades",
                                         "win_rate", "profit_factor", "exposure")}}}
        out = {"name": name, "equity": np.round(eq / eq[0], 5).tolist(), "periods": per, "years": _years(days, eq),
               "random_years_mean": {y: float(np.mean([yy[y] for yy in r_years])) for y in r_years[0]}}
        return {**out, **(extra or {})}

    legs = []
    for sp in specs:
        d = sp["data"]
        sim, eq = run(sp, eq0)
        exposure = (_occupancy(sim, d) & window[sp["tf"]]).sum() / window[sp["tf"]].sum()
        inwin = (d.session_date[sim.entry_idx] >= s64) & (d.session_date[sim.entry_idx] <= e64)
        sp["pool"] = (sim.exit_idx[inwin] - sim.entry_idx[inwin] + 1).astype(np.int64)
        sp["p_long"] = float(np.mean(sim.side[inwin] > 0))
        rng = np.random.default_rng([fcfg.seed, sp["order"]])
        rr = []
        for _ in range(n_sims):
            r_sim, r_eq = rand(sp, exposure, eq0, rng)
            rr.append(([(r_sim, d)], r_eq))
        s_sim, s_eq = run(sp, share)
        sp.update(sim=sim, eq=eq, sleeve_sim=s_sim, sleeve_eq=s_eq, exposure=exposure)
        legs.append(block(sp["name"], eq, [(sim, d)], rr,
                          {"order": sp["order"], "run_id": run_id, "config_id": sp["cand"]["config_id"],
                           "settings": sp["cand"]["params"], "settings_text": _settings_text(sp["cand"]["params"]),
                           "random": {"median_trade_bars": float(np.median(sp["pool"])), "p_long": sp["p_long"]}}))
        for k in periods:
            P = legs[-1]["periods"][k]
            typer.echo(f"{sp['name']} {k}: return {P['stats']['net_return']:+.1%}, Sharpe {P['stats']['sharpe']:.2f}, "
                       f"PF {P['stats']['profit_factor']:.2f}, beats {P['luck']['pct_sharpe']:.0%} of random on Sharpe")

    # ---- holdout acceptance (frozen in picks.json): each pick alone, plus a 1.5x-cost run ----
    verdicts = None
    if holdout:
        acc = man["acceptance"]
        ec_s = scale_variable_costs(ec, acc["net_return_positive_at_cost_multiplier"])
        verdicts = []
        for sp, lg in zip(specs, legs):
            st = lg["periods"]["holdout"]["stats"]
            s_sim, s_eq = run(sp, eq0, ec_s)
            stressed = float(s_eq[-1] / s_eq[0] - 1)
            checks = {"Sharpe ≥ 0.30": (st["sharpe"] or -9) >= acc["min_sharpe"],
                      "PF ≥ 1.10": (st["profit_factor"] or 0) >= acc["min_profit_factor"],
                      "drawdown ≥ −30%": st["max_drawdown"] >= acc["max_drawdown"],
                      "profitable at 1.5× costs": stressed > 0}
            verdicts.append({"name": sp["name"], "order": sp["order"], "config_id": sp["cand"]["config_id"],
                             "accepted": all(checks.values()), "checks": checks,
                             "failed": [k for k, v in checks.items() if not v],
                             "stats": st, "net_return_1_5x_costs": stressed,
                             "luck_pct_sharpe": lg["periods"]["holdout"]["luck"]["pct_sharpe"]})
            lg["acceptance"] = verdicts[-1]
            typer.echo(f"{sp['name']} acceptance: {'PASS' if verdicts[-1]['accepted'] else 'FAIL'} "
                       f"(1.5x costs: {stressed:+.1%}; failed: {verdicts[-1]['failed'] or 'none'})")
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        atomic_write_json(picks.parent / f"holdout_{stamp}.json", {
            "picks": picks_rel, "picks_sha256": _sha(man), "holdout_window": [str(start), str(end)],
            "data_access": info, "prior_holdout_accesses_this_folder": prior_access,
            "note": "Picks in frozen score order; holdout results are not used to re-rank or re-pick.",
            "results": verdicts})

    sa, ceq = account([sp["sim"] for sp in specs])
    rng = np.random.default_rng([fcfg.seed, 999])
    rr = []
    for _ in range(n_sims):
        r_sa, r_eq = account([rand(sp, sp["exposure"], eq0, rng)[0] for sp in specs])
        rr.append((list(zip(r_sa.sims, ds)), r_eq))

    sleq = np.sum([sp["sleeve_eq"] for sp in specs], axis=0)
    sizing = {"per_trade": per_trade, "cap": cap, "periods": {}}
    for k, (a, b) in periods.items():
        legs_sz = []
        for sp, n_c, tr in zip(specs, sa.contracts, sa.trimmed):
            ent = sp["data"].session_date[sp["sim"].entry_idx]
            t = (ent >= days[a]) & (ent <= days[b])
            kk = n_c[t]
            legs_sz.append({"order": sp["order"], "name": sp["name"], "signals": int(t.sum()),
                            "full": int(((kk > 0) & ~tr[t]).sum()), "trimmed": int(((kk > 0) & tr[t]).sum()),
                            "skipped": int((kk == 0).sum()),
                            "mean_contracts": float(kk[kk > 0].mean()) if (kk > 0).any() else None})
        sizing["periods"][k] = {"legs": legs_sz, "sleeves": pstats(sleq, [(sp["sleeve_sim"], sp["data"]) for sp in specs], k)}
    sleeve_curve = np.round(sleq / sleq[0], 5).tolist()

    rets = np.array([np.diff(sp["eq"]) / sp["eq"][:-1] for sp in specs])
    occs = [_occ_on_ref(sp["sim"], sp["data"]) for sp in specs]
    months = days.astype("datetime64[M]")

    def corr(x, y):
        return float(np.corrcoef(x, y)[0, 1]) if len(x) > 2 and x.std() > 0 and y.std() > 0 else None

    cor = {}
    for k, (a, b) in periods.items():
        if len(specs) < 2:
            cor[k] = None
            continue
        x, y = rets[0, a:b + 1], rets[1, a:b + 1]
        act = (x != 0) | (y != 0)
        mk = months[a:b + 1]
        um = np.unique(mk)
        mx = np.array([np.prod(1 + x[mk == m]) - 1 for m in um]); my = np.array([np.prod(1 + y[mk == m]) - 1 for m in um])
        o0, o1 = occs[0] & pbar[k], occs[1] & pbar[k]
        either = (o0 | o1).sum()
        cor[k] = {"daily": corr(x, y), "daily_active": corr(x[act], y[act]), "monthly": corr(mx, my),
                  "overlap_frac": float((o0 & o1).sum() / either) if either else None,
                  "both_down_days": int(((x < 0) & (y < 0)).sum()), "either_down_days": int(((x < 0) | (y < 0)).sum()),
                  "both_up_days": int(((x > 0) & (y > 0)).sum()), "active_days": int(act.sum())}
    win = 63
    roll = [None] * len(days)
    for t in range(win - 1, len(days)) if len(specs) > 1 else ():
        roll[t] = corr(rets[0, t - win + 1:t + 1], rets[1, t - win + 1:t + 1])
    combined = block(" + ".join(sp["name"] for sp in specs), ceq, list(zip(sa.sims, ds)), rr,
                     {"sizing": sizing, "sleeves_equity": sleeve_curve, "correlation": cor,
                      "rolling_corr": {"window": win, "values": [None if v is None else round(v, 3) for v in roll]}})
    for k in periods:
        P = combined["periods"][k]
        typer.echo(f"combined {k}: return {P['stats']['net_return']:+.1%}, Sharpe {P['stats']['sharpe']:.2f}, "
                   f"beats {P['luck']['pct_sharpe']:.0%}" + (f"; corr {cor[k]['daily']:.2f}" if cor[k] else ""))

    e_idx = ref.day_end_idx[dmask]
    prev = ref.day_end_idx[np.flatnonzero(dmask)[0] - 1] if np.flatnonzero(dmask)[0] > 0 else e_idx[0]
    idx = np.concatenate([[prev], e_idx])
    adj, raw = ref.close[idx], ref.close[idx] - ref.price_adj[idx]
    heq = np.concatenate([[1.0], np.cumprod(1 + np.diff(adj) / raw[:-1])])
    hold = {"name": f"Holding {sym}", "equity": np.round(heq, 5).tolist(), "years": _years(days, heq),
            "periods": {k: {"stats": _stats(heq[a:b + 2] * eq0, np.array([]), 0, 1.0)} for k, (a, b) in periods.items()}}

    out = {
        "kind": "portfolio", "market": sym, "market_name": market_name,
        "strategy_key": key, "strategy_name": label, "run_id": run_id,
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "period": [str(start), str(end)], "validation_start": str(fcfg.data.validation.start),
        "holdout": holdout, "prior_holdout_accesses": prior_access,
        "timeframe": " / ".join(tfs), "starting_equity": eq0, "n_sims": n_sims, "hold_bars": None,
        "notes": _notes(sym, holdout, n_sims, len(specs), picks_rel, verdicts),
        "days": [str(d) for d in days], "periods": {k: {"range": list(v), "label": labels[k]} for k, v in periods.items()},
        "legs": legs, "combined": combined, "hold": hold,
        "data_access": info,
        "source": " · ".join([f"linreg-trendlines-backtest/runs/funnel/{run_id}/", picks_rel,
                              cfg_path.relative_to(PROJECT_ROOT).as_posix(), "scripts/build_lt_portfolio.py"]),
    }
    path = SITE_ROOT / "data" / sym / f"{key}.json"
    path.write_text(json.dumps(out))
    typer.echo(f"wrote {path}")


if __name__ == "__main__":
    app()
