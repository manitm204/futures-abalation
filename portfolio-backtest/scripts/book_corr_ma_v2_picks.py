"""Do the MA crossover v2 validation passers (GC 15m EMA 3/610 session; CL 1h SMA 21/34 long, Topstep hours) add
anything to the live 8-strategy Topstep book (S2-S11)? Development + validation (2018-2024) only: the picks'
trade files stop at 2024-12-31 and their holdout has not been read.

1. Daily P&L correlation (1 micro each, every trade, no book rules) with each book strategy and with the sized book.
2. Time overlap with same-market book trades (rule 1: one trade per market; GC vs S10).
3. Book with and without each pick under the bot's rules (one trade per market, first come first served; ES and NQ
   never opposite), at the config.yaml sizes. Each pick is sized by rule B: $400 / its 2018-24 p90 loss per micro
   (as a share of notional) at a reference price: GC 3,621 (sizing_compare.py, 25 Nov 2026); CL at the last
   price in the clean data (no 25 Nov CL price on file).
"""
import glob
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import polars as pl

sys.path.insert(0, str(Path(__file__).resolve().parent))
from portfolio_review import CANDS, calendar, load_trades, stats  # noqa: E402

CANDS["ES mean-rev #8 (re-entry)"] = ("mr_es_8_reentry", "ES", "mean reversion", "S11")
NEW = {"GC MA 3/610": ("ma_gc_v2_ema3_610", "GC", 10.0), "CL MA 21/34": ("ma_cl_v2_sma21_34", "CL", 100.0)}
for n, (stem, mkt, _) in NEW.items():
    CANDS[n] = (stem, mkt, "MA crossover", "new")
BOOK = {"NQ open-sweep #64": ("S2", 3), "RTY month-end #51": ("S4", 5), "NQ noise-band #1": ("S6", 1),
        "ES BB-KC #271": ("S7", 2), "NQ month-end #77": ("S8", 1), "ES BB-KC #14": ("S9", 2),
        "GC open-sweep #7": ("S10", 6), "ES mean-rev #8 (re-entry)": ("S11", 1)}
P = {"dev": ("2018-01-01", "2022-12-31"), "val": ("2023-01-01", "2024-12-31")}
T = load_trades()
D = calendar(T)
D = D[D <= "2024-12-31"]
ROOT = Path(__file__).resolve().parents[2]


def daily(name, size=1, t=None):
    t = T[name] if t is None else t
    return (t.pnl_micro * size).groupby(t.session).sum().reindex(D, fill_value=0.0)


def bot_book(names):
    allt = pd.concat([T[n] for n in names], ignore_index=True)
    allt = allt[allt.session <= "2024-12-31"].sort_values(["entry_ts", "strategy"]).reset_index(drop=True)
    keep, open_, why = np.zeros(len(allt), bool), [], []
    for i, r in enumerate(allt.itertuples(index=False)):
        open_ = [o for o in open_ if o[0] > r.entry_ts]
        w = ""
        # a strategy's own stop-and-reverse (entry at the bar its last trade exits) is a close-and-reverse, not a clash
        same = [s for _, m, _, s, xt in open_ if m == r.market and not (s == r.strategy and xt <= r.entry_ts)]
        hedge = [s for _, m, sd, s, _ in open_ if {m, r.market} == {"ES", "NQ"} and sd != r.side]
        if same:
            w = "rule1:" + ",".join(sorted(set(same)))
        elif hedge:
            w = "rule2:" + ",".join(sorted(set(hedge)))
        why.append(w)
        if not w:
            keep[i] = True
            open_.append((r.exit_end, r.market, r.side, r.strategy, r.exit_ts))
    allt["kept"], allt["why"] = keep, why
    return allt


def sized_daily(book, sizes):
    k = book[book.kept]
    return (k.pnl_micro * k.strategy.map(sizes)).groupby(k.session).sum().reindex(D, fill_value=0.0)


def raw_prices(market):
    fs = sorted(glob.glob(str(ROOT / f"mean-reversion-backtest/data/clean/symbol={market}/timeframe=1min/year=*/month=*/part-0.parquet")))
    df = pl.concat([pl.read_parquet(f, columns=["bar_open_ts", "open", "price_adjustment"]) for f in fs]).sort("bar_open_ts")
    return pd.Series((df["open"] - df["price_adjustment"]).to_numpy(),
                     index=pd.DatetimeIndex(df["bar_open_ts"].dt.replace_time_zone(None).to_numpy()))


base_names = list(BOOK)
sizes = {n: sz for n, (_, sz) in BOOK.items()}
book0 = bot_book(base_names)
bd = sized_daily(book0, sizes)
print(f"calendar {D[0].date()} .. {D[-1].date()}, {len(D)} days\n")

for NEWN, (stem, mkt, micro_mult) in NEW.items():
    print("=" * 100, f"\n{NEWN}  ({stem})\n")
    new_d = daily(NEWN)
    rows = []
    for n, (sid, sz) in BOOK.items():
        d = daily(n)
        row = {"strategy": f"{sid} {n}"}
        for p, (a, b) in P.items():
            row[f"corr {p}"] = round(new_d[a:b].corr(d[a:b]), 3)
        both = (new_d != 0) & (d != 0)
        row["days both trade"] = int(both.sum())
        row["corr on those days"] = round(new_d[both].corr(d[both]), 3) if both.sum() > 10 else None
        rows.append(row)
    row = {"strategy": "BOOK (sized, bot rules)"}
    for p, (a, b) in P.items():
        row[f"corr {p}"] = round(new_d[a:b].corr(bd[a:b]), 3)
    rows.append(row)
    print("1. Daily P&L correlation (1 micro, all its trades)")
    print(pd.DataFrame(rows).set_index("strategy").to_string(), "\n")

    nt = T[NEWN][T[NEWN].session <= "2024-12-31"]
    for n in BOOK:
        if CANDS[n][1] != mkt:
            continue
        o = T[n]
        hit = sum(len(o[(o.entry_ts < r.exit_end) & (o.exit_end > r.entry_ts)]) > 0 for r in nt.itertuples(index=False))
        print(f"2. {NEWN} trades overlapping {BOOK[n][0]} {n} in time: {hit} of {len(nt)} ({hit / len(nt):.1%})\n")

    px = raw_prices(mkt)
    ref = 3621.0 if mkt == "GC" else float(px.iloc[-1])
    notional = np.array([px.asof(t) for t in nt.entry_ts]) * micro_mult
    loss_pct = (-nt.pnl_micro / notional)[nt.pnl_micro < 0]
    p90 = float(loss_pct.quantile(0.9))
    size = int(np.clip(round(400 / (p90 * ref * micro_mult)), 1, 20))
    print(f"3. p90 loss per micro = {100 * p90:.3f}% of notional = ${p90 * ref * micro_mult:.0f} at {mkt} {ref:,.1f} "
          f"-> rule B size {size}")
    book1 = bot_book(base_names + [NEWN])
    sizes1 = sizes | {NEWN: size}
    b1 = sized_daily(book1, sizes1)
    alone = daily(NEWN, size)

    def summ(d, label, book=None, sz=sizes):
        out = {"book": label}
        for p, (a, b) in P.items():
            s = stats(d[a:b])
            out[f"{p} $/yr"] = round(s["per_year"])
            out[f"{p} Sharpe"] = round(s["sharpe"], 2)
            out[f"{p} maxDD"] = round(s["max_dd"])
        s = stats(d)
        out["all Sharpe"], out["all maxDD"], out["worst day"] = round(s["sharpe"], 2), round(s["max_dd"]), round(s["worst_day"])
        if book is not None:
            k = book[book.kept]
            pnl = k.pnl_micro * k.strategy.map(sz)
            out["trade PF"] = round(pnl[pnl > 0].sum() / -pnl[pnl < 0].sum(), 2)
        return out

    print(pd.DataFrame([summ(bd, "book (8)", book0), summ(b1, f"book + {NEWN}", book1, sizes1),
                        summ(alone, f"{NEWN} alone x{size}")]).set_index("book").T.to_string(), "\n")
    n1 = book1[book1.strategy == NEWN]
    print(f"{NEWN} trades kept {int(n1.kept.sum())} of {len(n1)}; blocked by:",
          n1[~n1.kept].why.str.split(":").str[1].value_counts().to_dict(),
          f"; blocked P&L (1 micro) ${n1[~n1.kept].pnl_micro.sum():,.0f}; kept P&L (1 micro) ${n1[n1.kept].pnl_micro.sum():,.0f}")
    for n in base_names:
        a_ = book0[(book0.strategy == n) & book0.kept]
        b_ = book1[(book1.strategy == n) & book1.kept]
        lost = a_.merge(b_[["entry_ts", "strategy"]], how="left", indicator=True)
        lost = lost[lost["_merge"] == "left_only"]
        if len(lost):
            print(f"   lost from {BOOK[n][0]} {n}: {len(lost)} trades, ${(lost.pnl_micro * sizes[n]).sum():,.0f}")
    print()
