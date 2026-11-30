"""Month-by-month calendar check: the chosen turn-of-month days against random days of the same month.

For one frozen month-end config (same entry/exit clock, stop and costs), every NYSE trading day
from 2018 to the end of the data gets its own long trade, so the return of ANY day is known. Then,
for every complete calendar month:
  actual  = the config's own days (e.g. first 3 + last 3 trading days)
  random  = the same number of days drawn at random from that month, the same clock and stop
The random draw is repeated `--n-sims` times for all months at once, giving a distribution of
"what this clock earns on random days" to put the actual result against.

Two random pools: `any` = every trading day of the month (FOMC days skipped if the config skips
them), `mid` = only days that are NOT among the month's last 5 / first 4 trading days (the pure
placebo). Return per trade = realized P&L / (contracts x entry price): a 1x-notional return after
slippage and commission, so sizing and equity compounding do not matter.

This reads all data 2018 to the data end, including the holdout, so it needs
--confirm-holdout-access and is written to the data-access ledger (command: monte_carlo). The
configs were chosen with 2018-2024 data and checked on the holdout, so the table is split into
2018-2024 and 2025+.

Usage:
  PYTHONPATH=. python scripts/run_me_monte_carlo.py --experiment-id me_nq_v2 \
      --config configs/funnel/me_funnel_nq_v2.yaml --manifest runs/funnel/me_nq_v2/holdout_selection_77_117.json \
      --dev-order 77 --k 3 --confirm-holdout-access
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

import numpy as np
import typer

from scripts.run_me_funnel import PROJECT_ROOT, _frames, _params, _select_space, _sha
from src.experiments.data_access import authorize_holdout_access
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.strategies.month_end.backtest import MEData, eligible_days, simulate_month_end

app = typer.Typer(add_completion=False)


def _stats(rets: np.ndarray, months: np.ndarray) -> dict:
    """rets: trade returns in order; months: month index per trade."""
    if len(rets) == 0:
        return {"trades": 0}
    mon = np.bincount(months, weights=rets)
    mon = mon[np.unique(months)]
    sd = mon.std(ddof=1) if len(mon) > 1 else np.nan
    return {"trades": int(len(rets)), "mean_bp": float(rets.mean() * 1e4), "win": float((rets > 0).mean()),
            "total_pct": float(rets.sum() * 100), "monthly_sharpe": float(mon.mean() / sd * np.sqrt(12)) if sd else None}


@app.command()
def main(
    experiment_id: str = typer.Option(...),
    config: Path = typer.Option(...),
    manifest: Path = typer.Option(..., help="A frozen selection manifest (its hash authorizes the data read)"),
    dev_order: int = typer.Option(...),
    k: int = typer.Option(..., help="Days per month for the random draw"),
    n_sims: int = typer.Option(10000),
    split: str = typer.Option("2025-01-01", help="Start of the post-selection period"),
    confirm_holdout_access: bool = typer.Option(False),
    runs_root: Path = typer.Option(PROJECT_ROOT / "runs" / "funnel"),
) -> None:
    sel = json.loads(manifest.read_text())
    auth = authorize_holdout_access(manifest_sha256=_sha(sel), confirm=confirm_holdout_access, command="monte_carlo")
    fcfg = load_funnel_config(config)
    _select_space(fcfg)
    ec = load_execution_config(fcfg)
    exp = runs_root / experiment_id
    cand = next(c for c in json.loads((exp / "frozen_representatives.json").read_text())["candidates"]
                if c["config_id"] in {x["config_id"] for x in sel["candidates"] if x["dev_order"] == dev_order})
    p = _params(cand["params"])
    frames, _ = _frames(fcfg, fcfg.symbol, "holdout", command="monte_carlo", experiment_id=experiment_id,
                        authorization=auth)
    data = MEData(frames[f"{fcfg.symbol}|1min"])
    S = len(data.days)

    # one long trade on every trading day (same clock, stop, costs)
    sim = simulate_month_end(data, p, exec_config=ec, starting_equity=ec.starting_equity,
                             day_mask=np.ones(S, dtype=bool))
    day_ret = np.full(S, np.nan)
    sess = data.sess[sim.entry_idx]
    day_ret[sess] = sim.realized_pnl / (sim.quantity * sim.entry_px)

    actual = eligible_days(data, p) & ~np.isnan(day_ret)
    dates = data.day_list
    ym = np.array([d.year * 12 + d.month - 1 for d in dates])
    months = np.unique(ym)[:-1]   # the last data month is partial (data ends mid-month): dropped

    no_fomc = ~data.is_fomc if p.event_filter != "none" else np.ones(S, dtype=bool)
    pool_any = ~np.isnan(day_ret) & no_fomc
    pool_mid = pool_any & (data.rank > 5) & (data.rank_start > 4)

    rng = np.random.default_rng(fcfg.seed)
    split_d = date.fromisoformat(split)
    rows, sims = [], {"any": [], "mid": []}
    act_months = []
    for m in months:
        days = np.flatnonzero(ym == m)
        a = days[actual[days]]
        act_months.append((m, a))
    # random draws: for each pool, S x months matrix of sums, plus per-trade returns for win/mean
    out = {}
    for name, pool in (("any", pool_any), ("mid", pool_mid)):
        tot = np.zeros((n_sims, len(months)))      # sum of returns per month
        cnt = np.zeros(len(months))
        wins = np.zeros((n_sims, len(months)))
        for i, m in enumerate(months):
            cand_days = np.flatnonzero((ym == m) & pool)
            kk = min(k, len(cand_days))
            cnt[i] = kk
            if kk == 0:
                continue
            pick = np.argsort(rng.random((n_sims, len(cand_days))), axis=1)[:, :kk]
            r = day_ret[cand_days][pick]
            tot[:, i] = r.sum(axis=1)
            wins[:, i] = (r > 0).sum(axis=1)
        out[name] = (tot, cnt, wins)

    mdate = np.array([date(int(m // 12), int(m % 12) + 1, 1) for m in months])
    periods = {"all": np.ones(len(months), bool), "to_2024": mdate < split_d, "from_2025": mdate >= split_d}
    result = {"experiment_id": experiment_id, "dev_order": dev_order, "symbol": fcfg.symbol, "k": k,
              "n_sims": n_sims, "settings": {"entry_min": p.entry_min, "exit": p.exit_rule, "window": p.window,
                                             "first_days": p.first_days, "stop_pct": p.stop_pct,
                                             "event_filter": p.event_filter},
              "first_month": str(mdate[0]), "last_month": str(mdate[-1]), "n_months": int(len(months)),
              "periods": {}}
    # per-month table
    month_rows = []
    for i, (m, a) in enumerate(act_months):
        month_rows.append({"month": f"{int(m // 12)}-{int(m % 12) + 1:02d}", "days": int(len(a)),
                           "actual_pct": float(day_ret[a].sum() * 100) if len(a) else 0.0,
                           "random_any_mean_pct": float(out["any"][0][:, i].mean() * 100),
                           "random_mid_mean_pct": float(out["mid"][0][:, i].mean() * 100)})
    result["months"] = month_rows

    for pname, sel_m in periods.items():
        idx = np.flatnonzero(sel_m)
        a_ret, a_mon = [], []
        for i in idx:
            a = act_months[i][1]
            a_ret.extend(day_ret[a].tolist())
            a_mon.extend([i] * len(a))
        act = _stats(np.array(a_ret), np.array(a_mon, dtype=int)) if a_ret else {"trades": 0}
        block = {"actual": act, "random": {}}
        n_tr = int(sum(len(act_months[i][1]) for i in idx))
        for name in ("any", "mid"):
            tot, cnt, wins = out[name]
            T = tot[:, idx]
            total = T.sum(axis=1) * 100
            trades = cnt[idx].sum()
            mean_bp = T.sum(axis=1) / trades * 1e4
            win = wins[:, idx].sum(axis=1) / trades
            mon_sd = T.std(axis=1, ddof=1)
            sharpe = T.mean(axis=1) / mon_sd * np.sqrt(12)
            pct = lambda x, v: float((x < v).mean() + 0.5 * (x == v).mean())
            block["random"][name] = {
                "trades_per_sim": float(trades),
                "mean_total_pct": float(total.mean()), "p5_total_pct": float(np.percentile(total, 5)),
                "p95_total_pct": float(np.percentile(total, 95)),
                "mean_bp": float(mean_bp.mean()), "p5_bp": float(np.percentile(mean_bp, 5)),
                "p95_bp": float(np.percentile(mean_bp, 95)), "win_mean": float(win.mean()),
                "sharpe_mean": float(np.nanmean(sharpe)),
                "p_beat_total": pct(total, act["total_pct"]) if n_tr else None,
                "p_beat_sharpe": pct(sharpe, act["monthly_sharpe"]) if n_tr and act.get("monthly_sharpe") else None,
                "months_actual_beats_random_mean": int(sum(
                    day_ret[act_months[i][1]].sum() > tot[:, i].mean() for i in idx)),
                "n_months": int(len(idx)),
            }
        result["periods"][pname] = block

    # where does the effect sit? mean return by trading-day position in the month
    prof = {}
    for lab, mask in (("first_1", data.rank_start == 1), ("first_2", data.rank_start == 2),
                      ("first_3", data.rank_start == 3), ("first_4_5", (data.rank_start >= 4) & (data.rank_start <= 5)),
                      ("middle", (data.rank_start > 5) & (data.rank > 5)),
                      ("last_5_4", (data.rank >= 4) & (data.rank <= 5)),
                      ("last_3", data.rank == 3), ("last_2", data.rank == 2), ("last_1", data.rank == 1)):
        v = day_ret[mask & ~np.isnan(day_ret)]
        prof[lab] = {"days": int(len(v)), "mean_bp": float(v.mean() * 1e4), "win": float((v > 0).mean())}
    result["day_profile"] = prof

    out_path = exp / f"monte_carlo_{dev_order}.json"
    out_path.write_text(json.dumps(result, indent=1))
    typer.echo(f"wrote {out_path}")


if __name__ == "__main__":
    app()
