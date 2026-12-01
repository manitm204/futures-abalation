"""MA NQ 5m EMA 13/144 (Topstep hours) added to the live 8-strategy book three ways:
  fcfs      bot rules as today (one trade per market, first come first served; ES/NQ never opposite)
  (low_prio was tried and dropped: dropping interrupted MA trades whole, instead of closing them at the
   interrupt with partial P&L, biases it badly; doing it right needs minute prices.)
  low_prio  [not reported] MA only enters NQ when no book trade is open on NQ (and not opposite ES), never blocks a book trade;
            if a book NQ trade arrives while MA is open, MA's trade is cut at that entry (exit at that time is
            approximated by keeping MA's daily P&L only for trades that never overlap a book NQ trade)
  separate  MA in its own account / slot: no interaction, daily P&L simply added
Sizes: book per config.yaml, MA rule B (1 micro)."""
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


def bot_book(names, low=()):
    allt = pd.concat([T[n] for n in names], ignore_index=True).sort_values(["entry_ts", "strategy"]).reset_index(drop=True)
    keep, open_ = np.zeros(len(allt), bool), []
    for i, r in enumerate(allt.itertuples(index=False)):
        open_ = [o for o in open_ if o[0] > r.entry_ts]
        same = [o for o in open_ if o[1] == r.market]
        hedge = [o for o in open_ if {o[1], r.market} == {"ES", "NQ"} and o[2] != r.side]
        if r.strategy not in low:
            # a low-priority position never blocks: it is closed to make room (book trade kept)
            blockers = [o for o in same + hedge if o[3] not in low]
            if blockers:
                continue
            for o in [o for o in same + hedge if o[3] in low]:
                open_.remove(o); keep[o[4]] = False   # low-priority trade dropped (conservative: its P&L removed)
        elif same or hedge:
            continue
        keep[i] = True
        open_.append((r.exit_end, r.market, r.side, r.strategy, i))
    allt["kept"] = keep
    return allt


def dly(book):
    k = book[book.kept]
    return (k.pnl_micro * k.strategy.map(sizes)).groupby(k.session).sum().reindex(D, fill_value=0.0)


base = dly(bot_book(list(BOOK)))
ma = (T[NEW].pnl_micro).groupby(T[NEW].session).sum().reindex(D, fill_value=0.0)
var = {"book (8)": base, "fcfs": dly(bot_book(list(BOOK) + [NEW])),
       "separate": base + ma, "MA alone x1": ma}
rows = []
for lab, d in var.items():
    o = {"book": lab}
    for p, (a, b) in P.items():
        s = stats(d[a:b]); o[f"{p} $/yr"] = round(s["per_year"]); o[f"{p} SR"] = round(s["sharpe"], 2); o[f"{p} DD"] = round(s["max_dd"])
    s = stats(d); o["all SR"], o["all DD"], o["worst day"] = round(s["sharpe"], 2), round(s["max_dd"]), round(s["worst_day"])
    rows.append(o)
print(pd.DataFrame(rows).set_index("book").T.to_string())
