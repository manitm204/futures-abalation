"""Does Trendline Hedge ES v2 #3 (5m, day session, flat at the close) add anything to the live 8-strategy book (S2-S11),
and how does it compare with the book's other ES strategies (S7/S9 BB-KC squeeze, S11 mean reversion)?

1. Daily P&L correlation (1 micro each, every trade, no book rules) with each book strategy and
   with the sized book, per period.
2. Time overlap: how often TH would be in ES while S7/S9/S11 already hold ES (rule 1), or
   opposite an open NQ trade (rule 2).
3. Book with and without TH under the bot's rules (one trade per market, first come first served;
   ES and NQ never opposite), at the config.yaml sizes. TH is sized by rule B ($400 / its 2018-24
   p90 loss per micro at the last ES close in the data).
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from portfolio_review import CANDS, PERIODS, calendar, load_trades, stats  # noqa: E402

CANDS["ES mean-rev #8 (re-entry)"] = ("mr_es_8_reentry", "ES", "mean reversion", "S11")
NEW = "ES trendline #3"
CANDS[NEW] = ("th_es_3", "ES", "trendline hedge", "new")
BOOK = {"NQ open-sweep #64": ("S2", 3), "RTY month-end #51": ("S4", 5), "NQ noise-band #1": ("S6", 1),
        "ES BB-KC #271": ("S7", 2), "NQ month-end #77": ("S8", 1), "ES BB-KC #14": ("S9", 2),
        "GC open-sweep #7": ("S10", 6), "ES mean-rev #8 (re-entry)": ("S11", 1)}
T = load_trades()
D = calendar(T)
P = {k: v for k, v in PERIODS.items() if k != "all"}


def daily(name, size=1, t=None):
    t = T[name] if t is None else t
    return (t.pnl_micro * size).groupby(t.session).sum().reindex(D, fill_value=0.0)


def bot_book(names):
    allt = pd.concat([T[n] for n in names], ignore_index=True).sort_values(["entry_ts", "strategy"]).reset_index(drop=True)
    keep, open_, why = np.zeros(len(allt), bool), [], []
    for i, r in enumerate(allt.itertuples(index=False)):
        open_ = [o for o in open_ if o[0] > r.entry_ts]
        w = ""
        same = [s for _, m, _, s in open_ if m == r.market]
        hedge = [s for _, m, sd, s in open_ if {m, r.market} == {"ES", "NQ"} and sd != r.side]
        if same:
            w = "rule1:" + ",".join(sorted(set(same)))
        elif hedge:
            w = "rule2:" + ",".join(sorted(set(hedge)))
        why.append(w)
        if not w:
            keep[i] = True
            open_.append((r.exit_end, r.market, r.side, r.strategy))
    allt["kept"], allt["why"] = keep, why
    return allt


def sized_daily(book, sizes):
    k = book[book.kept]
    return (k.pnl_micro * k.strategy.map(sizes)).groupby(k.session).sum().reindex(D, fill_value=0.0)


# ---- 0. head to head with the book's ES strategies (1 micro, all trades, no book rules)
print("0. Head to head, 1 micro each, every trade (Sharpe is size-free; $/yr is per micro)")
hh = []
for n in [NEW, "ES BB-KC #271", "ES BB-KC #14", "ES mean-rev #8 (re-entry)"]:
    t = T[n]
    row = {"strategy": n}
    for p, (a, b) in P.items():
        tt = t[(t.session >= a) & (t.session <= b)]
        st = stats(daily(n)[a:b])
        w, l = tt.pnl_micro[tt.pnl_micro > 0].sum(), -tt.pnl_micro[tt.pnl_micro < 0].sum()
        row[f"{p} Sharpe"] = round(st["sharpe"], 2)
        row[f"{p} $/yr"] = round(st["per_year"])
        row[f"{p} PF"] = round(w / l, 2) if l else None
        row[f"{p} trades/yr"] = round(len(tt) / (len(daily(n)[a:b]) / 252))
    hh.append(row)
print(pd.DataFrame(hh).set_index("strategy").T.to_string(), "\n")

# ---- 1. correlations
print(f"calendar {D[0].date()} .. {D[-1].date()}, {len(D)} days\n")
new_d = daily(NEW)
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
base_names = list(BOOK)
sizes = {n: sz for n, (_, sz) in BOOK.items()}
book0 = bot_book(base_names)
bd = sized_daily(book0, sizes)
row = {"strategy": "BOOK (sized, bot rules)"}
for p, (a, b) in P.items():
    row[f"corr {p}"] = round(new_d[a:b].corr(bd[a:b]), 3)
rows.append(row)
nq_raw = sum(daily(n) for n in BOOK if CANDS[n][1] == "ES")
row = {"strategy": "ES legs of the book (S7+S9+S11, 1 micro)"}
for p, (a, b) in P.items():
    row[f"corr {p}"] = round(new_d[a:b].corr(nq_raw[a:b]), 3)
rows.append(row)
print("1. Daily P&L correlation of TH (1 micro, all its trades)")
print(pd.DataFrame(rows).set_index("strategy").to_string(), "\n")

# pairwise correlation among the existing book for context (all period)
M = pd.DataFrame({BOOK[n][0]: daily(n) for n in BOOK} | {"TH": new_d})
C = M.corr()
off = C.where(~np.eye(len(C), dtype=bool))
print("book pairwise daily corr, all period: existing pairs median "
      f"{np.nanmedian(off.drop('TH').drop(columns='TH').values):.3f}, max "
      f"{np.nanmax(off.drop('TH').drop(columns='TH').values):.3f}; TH vs book median "
      f"{off.loc['TH'].drop('TH').median():.3f}\n")

# ---- 2. overlap
nt = T[NEW]
ov = {}
for n in BOOK:
    o = T[n]
    if CANDS[n][1] not in ("NQ", "ES"):
        continue
    hit = 0
    for r in nt.itertuples(index=False):
        s = o[(o.session == r.session)]
        s = s[(s.entry_ts < r.exit_end) & (s.exit_end > r.entry_ts)]
        if CANDS[n][1] == "ES":
            hit += len(s) > 0
        else:
            hit += (s.side != r.side).any()
    ov[f"{BOOK[n][0]} {n}"] = {"kind": "same market (rule 1)" if CANDS[n][1] == "ES" else "NQ opposite (rule 2)",
                               "TH trades overlapping": hit, "share": round(hit / len(nt), 3)}
print("2. TH trades (of", len(nt), ") that overlap in time with each strategy's trades")
print(pd.DataFrame(ov).T.to_string(), "\n")

# ---- 3. book with TH
cal = nt[nt.entry_ts <= "2024-12-31"]
import polars as pl  # noqa: E402
import glob  # noqa: E402
ROOT = Path(__file__).resolve().parents[2]
fs = sorted(glob.glob(str(ROOT / "mean-reversion-backtest/data/clean/symbol=ES/timeframe=1min/year=*/month=*/part-0.parquet")))
df = pl.concat([pl.read_parquet(f, columns=["bar_open_ts", "open", "price_adjustment"]) for f in fs]).sort("bar_open_ts")
px = pd.Series((df["open"] - df["price_adjustment"]).to_numpy(),
               index=pd.DatetimeIndex(df["bar_open_ts"].dt.replace_time_zone(None).to_numpy()))
notional = np.array([px.asof(t) for t in cal.entry_ts]) * 5.0
loss_pct = (-cal.pnl_micro / notional)[cal.pnl_micro < 0]
p90 = float(loss_pct.quantile(0.9))
LAST = float(px.iloc[-1])
size151 = int(np.clip(round(400 / (p90 * LAST * 5.0)), 1, 20))
import os  # noqa: E402
size151 = int(os.environ.get("TH_SIZE", size151))
print(f"3. TH p90 loss per micro = {100 * p90:.3f}% of notional = ${p90 * LAST * 5:.0f} at ES {LAST:,.0f} -> rule B size {size151}")

book1 = bot_book(base_names + [NEW])
sizes1 = sizes | {NEW: size151}
b1 = sized_daily(book1, sizes1)
alone = daily(NEW, size151)


def summ(d, label, book=None):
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
        pnl = k.pnl_micro * k.strategy.map(sizes1)
        out["trade PF"] = round(pnl[pnl > 0].sum() / -pnl[pnl < 0].sum(), 2)
    return out


print(pd.DataFrame([summ(bd, "book (8)", book0), summ(b1, "book + TH", book1),
                    summ(alone, f"TH alone x{size151}")]).set_index("book").T.to_string(), "\n")

n1 = book1[book1.strategy == NEW]
print(f"TH trades kept {int(n1.kept.sum())} of {len(n1)}; blocked by:",
      n1[~n1.kept].why.str.split(":").str[1].value_counts().to_dict(),
      f"; P&L of blocked TH trades (1 micro) ${n1[~n1.kept].pnl_micro.sum():,.0f}",
      f"; P&L of kept TH trades (1 micro) ${n1[n1.kept].pnl_micro.sum():,.0f}")
for p, (a, b) in P.items():
    k = n1[n1.kept & (n1.session >= a) & (n1.session <= b)]
    print(f"   kept TH {p}: {len(k)} trades, ${k.pnl_micro.sum() * size151:,.0f} at x{size151}")
print("existing strategies' trades lost to TH (blocked now, kept before):")
for n in base_names:
    a_ = book0[(book0.strategy == n) & book0.kept]
    b_ = book1[(book1.strategy == n) & book1.kept]
    lost = a_.merge(b_[["entry_ts", "strategy"]], how="left", indicator=True)
    lost = lost[lost["_merge"] == "left_only"]
    if len(lost):
        print(f"   {BOOK[n][0]} {n}: {len(lost)} trades, ${(lost.pnl_micro * sizes[n]).sum():,.0f} "
              f"(holdout {len(lost[lost.session >= '2025-01-01'])} trades, "
              f"${(lost[lost.session >= '2025-01-01'].pnl_micro * sizes[n]).sum():,.0f})")
