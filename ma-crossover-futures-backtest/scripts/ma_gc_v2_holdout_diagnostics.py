import json
from datetime import date
from pathlib import Path
import numpy as np
from scripts.run_ma_funnel import _params, _select_space, _sha, _frames
from src.analysis.daily_performance import daily_equity, window_metrics
from src.experiments.data_access import authorize_holdout_access
from src.experiments.funnel_config import load_execution_config, load_funnel_config
from src.experiments.funnel_prep import _metric_kwargs
from src.experiments.nb_random_entry import simulate_random_intraday
from src.strategies.ma_futures.backtest import MAData, scale_variable_costs, simulate_ma
man = Path("runs/funnel/ma_gc_v2/selection_manifest_holdout.json")
sel = json.loads(man.read_text())
auth = authorize_holdout_access(manifest_sha256=_sha(sel), confirm=True, command="final-test-diagnostics")
fcfg = load_funnel_config(Path("configs/funnel/ma_funnel_gc_v2.yaml")); _select_space(fcfg)
ec = load_execution_config(fcfg); eq0, mk = ec.starting_equity, _metric_kwargs(fcfg)
fr, info = _frames(fcfg, "GC", "holdout", command="final-test-diagnostics", experiment_id="ma_gc_v2", authorization=auth)
d = MAData(fr["GC|15min"]); p = _params(sel["candidates"][0]["params"])
h0, end = date(2025, 1, 1), date.fromisoformat(info["actual_last_session"])
def met(sim, s=h0, e=end):
    m, _ = window_metrics(sim, d, daily_equity(sim, d, eq0), start=s, end=e, starting_equity=eq0, **mk); return m
sim = simulate_ma(d, p, exec_config=ec, starting_equity=eq0)
m = met(sim); print("holdout", {k: round(m[k], 3) for k in ("net_return", "sharpe", "profit_factor", "max_drawdown")}, m["n_completed_trades"])
sd = d.session_date[sim.entry_idx]; w = sd >= np.datetime64(h0)
for s, lab in ((1, "long"), (-1, "short")):
    k = w & (sim.side == s); print(lab, int(k.sum()), "trades, pnl $", round(float(sim.realized_pnl[k].sum())))
for y in (2025, 2026):
    k = w & (sd.astype("datetime64[Y]").astype(int) + 1970 == y)
    print(y, int(k.sum()), "trades; long $", round(float(sim.realized_pnl[k & (sim.side > 0)].sum())), "short $", round(float(sim.realized_pnl[k & (sim.side < 0)].sum())))
m15 = met(simulate_ma(d, p, exec_config=scale_variable_costs(ec, 1.5), starting_equity=eq0))
print("1.5x costs: ret", round(m15["net_return"], 4), "SR", round(m15["sharpe"], 2), "PF", round(m15["profit_factor"], 2))
x = np.sort(sim.realized_pnl[w])[::-1]; print("top5 $", round(float(x[:5].sum())), "total $", round(float(x.sum())))
full = met(sim, date(2018, 1, 1), end); print("2018-2026 full: ret", round(full["net_return"], 3), "SR", round(full["sharpe"], 2), "PF", round(full["profit_factor"], 2))
lens = (sim.exit_idx[w] - sim.entry_idx[w] + 1); pl_ = float(np.mean(sim.side[w] > 0))
rng = np.random.default_rng([fcfg.seed, 777]); sh = []
for _ in range(300):
    r = simulate_random_intraday(d, "GC", exec_config=ec, starting_equity=eq0, window_start=h0, window_end=end,
                                 exposure=m["exposure"], length_pool=lens, p_long=pl_, rng=rng)
    v = met(r)["sharpe"]; sh.append(np.nan if v is None else v)
sh = np.array(sh); print("random trades beaten:", round(float(np.mean(np.nan_to_num(sh, nan=-9) < m["sharpe"])), 2), "median random SR", round(float(np.nanmedian(sh)), 2))
