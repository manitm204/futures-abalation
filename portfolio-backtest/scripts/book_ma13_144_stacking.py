"""MA NQ 5m EMA 13/144 (Topstep hours, long only, 1 micro) with same-direction stacking on NQ.

Rules, walking all trades in entry order (an open trade blocks a new one when the rule says so):
  current   live bot: one open trade per market (rule 1); ES and NQ never opposite (rule 2)
  A         current rule among the 8 book strategies; MA may stack on any same-direction position and only an
            opposite position blocks it (and MA, while open, blocks only opposite trades)
  B         same-direction stacking for every strategy: only an opposite position on the same market, or
            ES vs NQ opposite, blocks a trade
Book sizes per config.yaml; MA 1 micro (rule B sizing)."""
import sys
from pathlib import Path
import numpy as np
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
from portfolio_review import CANDS, PERIODS, calendar, load_trades, stats  # noqa: E402

CANDS["ES mean-rev #8 (re-entry)"] = ("mr_es_8_reentry", "ES", "mean reversion", "S11")
NEW = "NQ MA 13/144"
CANDS[NEW] = ("ma_nq_ema13_144", "NQ", "MA crossover", "new")
BOOK = {"NQ open-sweep #64": ("S2", 3), "RTY month-end #51": ("S4", 5), "NQ noise-band #1": ("S6", 1),
        "ES BB-KC #271": ("S7", 2), "NQ month-end #77": ("S8", 1), "ES BB-KC #14": ("S9", 2),
        "GC open-sweep #7": ("S10", 6), "ES mean-rev #8 (re-entry)": ("S11", 1)}
T = load_trades(); D = calendar(T)
P = {k: v for k, v in PERIODS.items() if k != "all"}
sizes = {n: sz for n, (_, sz) in BOOK.items()} | {NEW: 1}


def blocks(o, r, mode):
    """Does open trade o = (exit_end, market, side, strategy) block new trade r?"""
    opp_same = o[1] == r.market and o[2] != r.side
    opp_hedge = {o[1], r.market} == {"ES", "NQ"} and o[2] != r.side
    if opp_same or opp_hedge:
        return True
    if o[1] != r.market:
        return False
    if mode == "current":
        return True
    if mode == "A":
        return NEW not in (o[3], r.strategy)   # among book strategies the one-per-market rule stays
    return False                                # B: same-direction stacking for all


def run(names, mode):
    allt = pd.concat([T[n] for n in names], ignore_index=True).sort_values(["entry_ts", "strategy"]).reset_index(drop=True)
    keep, by = np.zeros(len(allt), bool), [""] * len(allt)
    open_, max_nq = [], 0
    for i, r in enumerate(allt.itertuples(index=False)):
        open_ = [o for o in open_ if o[0] > r.entry_ts]
        b = [o[3] for o in open_ if blocks(o, r, mode)]
        if b:
            by[i] = ",".join(sorted(set(b)))
            continue
        keep[i] = True
        open_.append((r.exit_end, r.market, r.side, r.strategy))
        max_nq = max(max_nq, sum(sizes[o[3]] for o in open_ if o[1] == "NQ"))
    allt["kept"], allt["by"] = keep, by
    return allt, max_nq


def dly(book):
    k = book[book.kept]
    return (k.pnl_micro * k.strategy.map(sizes)).groupby(k.session).sum().reindex(D, fill_value=0.0)


res, info = {}, {}
for lab, names, mode in (("book, current", list(BOOK), "current"), ("book + MA, current", list(BOOK) + [NEW], "current"),
                         ("book + MA, A (MA stacks)", list(BOOK) + [NEW], "A"),
                         ("book, B (all stack)", list(BOOK), "B"), ("book + MA, B (all stack)", list(BOOK) + [NEW], "B")):
    bk, mx = run(names, mode)
    res[lab], info[lab] = dly(bk), (bk, mx)
rows = []
for lab, d in res.items():
    o = {"book": lab}
    for p, (a, b) in P.items():
        s = stats(d[a:b]); o[f"{p} $/yr"] = round(s["per_year"]); o[f"{p} SR"] = round(s["sharpe"], 2); o[f"{p} DD"] = round(s["max_dd"])
    s = stats(d); o["all SR"], o["all DD"], o["worst day"] = round(s["sharpe"], 2), round(s["max_dd"]), round(s["worst_day"])
    o["max NQ micros"] = info[lab][1]
    rows.append(o)
print(pd.DataFrame(rows).set_index("book").T.to_string(), "\n")
for lab in ("book + MA, A (MA stacks)", "book + MA, B (all stack)"):
    bk = info[lab][0]
    m = bk[bk.strategy == NEW]
    print(f"{lab}: MA kept {int(m.kept.sum())}/{len(m)} legs (P&L kept ${m[m.kept].pnl_micro.sum():,.0f}, blocked "
          f"${m[~m.kept].pnl_micro.sum():,.0f}; blocked by {m[~m.kept].by.str.split(',').explode().value_counts().to_dict()})")
    base, _ = info["book, current" if "A" in lab else "book, B (all stack)"]
    for n in BOOK:
        a_ = base[(base.strategy == n) & base.kept]; b_ = bk[(bk.strategy == n) & bk.kept]
        lost = a_.merge(b_[["entry_ts", "strategy"]], how="left", indicator=True)
        lost = lost[lost["_merge"] == "left_only"]
        if len(lost):
            print(f"   {BOOK[n][0]} {n} loses {len(lost)} trades, ${(lost.pnl_micro * sizes[n]).sum():,.0f} "
                  f"(sides {lost.side.value_counts().to_dict()})")
