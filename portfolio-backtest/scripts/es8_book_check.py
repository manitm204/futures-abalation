"""Does ES 1h #8 mean reversion (Topstep re-entry version) improve the 7-strategy book?
Bot rules: R1 one open trade per market (first come, first served), R3 no opposite directions between ES and NQ.
1 micro each. Overnight ES #8 holds count as open across the 16:10-18:00 break (they reserve ES)."""
import sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
import portfolio_review as R
from portfolio_review import CANDS, calendar, combine_sim, load_trades, stats
from sizing_study import CORE

CANDS["ES mean-rev #8 (re-entry)"] = ("mr_es_8_reentry", "ES", "mean reversion", "")
T = load_trades(); D = calendar(T)


def bot_book(names):
    allt = pd.concat([T[n] for n in names], ignore_index=True).sort_values(["entry_ts", "strategy"]).reset_index(drop=True)
    keep = np.zeros(len(allt), bool); open_ = []; why = []
    for i, r in enumerate(allt.itertuples(index=False)):
        open_ = [o for o in open_ if o[0] > r.entry_ts]
        w = ""
        if any(m == r.market for _, m, _, _ in open_): w = "R1"
        elif any({m, r.market} == {"ES", "NQ"} and s != r.side for _, m, s, _ in open_): w = "R3"
        why.append((w, r.strategy, [st for _, m, _, st in open_ if w and (m == r.market or {m, r.market} == {"ES", "NQ"})]))
        if not w:
            keep[i] = True; open_.append((r.exit_end, r.market, r.side, r.strategy))
    out = allt.copy(); out["kept"] = keep; out["why"] = [w[0] for w in why]; out["blocked_by"] = [",".join(sorted(set(w[2]))) for w in why]
    return out


def summarize(t, label):
    k = t[t.kept]
    d = k.groupby("session").pnl_micro.sum().reindex(D, fill_value=0.0)
    s = stats(d); h = stats(d["2025":])
    a = combine_sim(d["2024":], 3000, 2000, True, 250); b = combine_sim(d["2024":], 4000, 2000, False, 250)
    cut = k.assign(c=k.groupby("strategy").pnl_micro.transform("mean") * 0.5).groupby("session").c.sum()
    hc = d - cut.reindex(D, fill_value=0.0)  # half-edge: every trade loses half its strategy's average trade
    ha = combine_sim(hc["2024":], 3000, 2000, True, 250)
    g, l = k.pnl_micro[k.pnl_micro > 0].sum(), -k.pnl_micro[k.pnl_micro < 0].sum()
    return {"book": label, "$/yr": round(s["per_year"]), "Sharpe": round(s["sharpe"], 2), "trade PF": round(g / l, 2), "max DD": round(s["max_dd"]),
            "Calmar": round(s["calmar"], 2), "worst day": round(s["worst_day"]), "hold $/yr": round(h["per_year"]), "hold Sharpe": round(h["sharpe"], 2),
            "hold DD": round(h["max_dd"]), "std50K pass 2024+": f"{a['pass_rate']:.0%} ({a['median_days_to_pass']:.0f}d)",
            "static pass 2024+": f"{b['pass_rate']:.0%}", "std pass, half edge": f"{ha['pass_rate']:.0%}"}, d


base = bot_book(CORE); new = bot_book(CORE + ["ES mean-rev #8 (re-entry)"])
rb, db = summarize(base, "core 7"); rn, dn = summarize(new, "core 7 + ES #8")
print(pd.DataFrame([rb, rn]).set_index("book").T.to_string())
es8 = new[new.strategy == "ES mean-rev #8 (re-entry)"]
alone = T["ES mean-rev #8 (re-entry)"].groupby("session").pnl_micro.sum().reindex(D, fill_value=0.0)
print("\nES #8 alone (1 micro):", {k: round(v, 2) if isinstance(v, float) else v for k, v in stats(alone).items() if k in ("per_year", "sharpe", "max_dd")},
      "holdout:", {k: round(v, 2) for k, v in stats(alone["2025":]).items() if k in ("per_year", "sharpe", "max_dd")})
print("ES #8 trades kept", int(es8.kept.sum()), "of", len(es8), "; blocked by:", es8[~es8.kept].blocked_by.value_counts().to_dict(),
      "; P&L of blocked ES #8 trades", round(es8[~es8.kept].pnl_micro.sum()))
lost = []
for n in CORE:
    a_ = base[(base.strategy == n) & base.kept]; b_ = new[(new.strategy == n) & new.kept]
    dl = len(a_) - len(b_)
    if dl:
        lost.append((n, dl, round(a_.pnl_micro.sum() - b_.pnl_micro.sum())))
print("core trades lost to ES #8 (strategy, trades, $ lost):", lost)
dk = new[new.kept & (new.strategy == "ES mean-rev #8 (re-entry)")].groupby("session").pnl_micro.sum().reindex(D, fill_value=0.0)
print("corr ES #8 (kept) vs core-7 book, daily: all", round(dk.corr(db), 3), " on days ES #8 trades", round(dk[dk != 0].corr(db[dk != 0]), 3))
for n in CORE:
    x = base[(base.strategy == n) & base.kept].groupby("session").pnl_micro.sum().reindex(D, fill_value=0.0)
    print(f"  corr with {n}: {dk.corr(x):+.3f}")
yr = pd.DataFrame({"core 7": db.groupby(db.index.year).sum(), "+ ES #8": dn.groupby(dn.index.year).sum()}).round(0)
yr["diff"] = yr["+ ES #8"] - yr["core 7"]
print(yr.to_string())
