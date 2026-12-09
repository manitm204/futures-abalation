"""Compare sizing techniques for the 8-strategy bot book on Topstep combine pass rates.

Trades: bot book rules (one trade per market, ES/NQ never opposite), 1-micro trade lists, 2018-Oct 2026.
Loss levels for B / C / F are % of notional from 2018-2024 losing trades (see loss_sizing_study.py).
Techniques (whole micros):
  A  1 micro each
  B  p90 loss = $400, rounded (min 1)
  C  max loss = $400, rounded (min 1)
  D  inverse volatility: equal daily-$ risk per strategy, trailing 126 days, monthly, scaled to B's
     daily book volatility (2018-24), rounded (min 1, max 20)
  E  shrunk-Sharpe risk budget (sizing_study 'sharpe' rule), same volatility target as D
  F  cushion-scaled p90: per-trade p90 loss = 20% of the cushion (balance - MLL floor; $400 at the
     start), rounded (min 1, max 20), recomputed every day from the path's own balance
Combine models (no time limit; 500 trading days max, then "unfinished"):
  standard 50K: +$3,000 target, $2,000 trailing end-of-day MLL locked at the start balance
  static     : +$4,000 target, $2,000 static MLL
  both with the bot's $250 MLL buffer and Topstep's 50% consistency target (best day <= 50% of the
  profit at the moment of passing; otherwise keep trading).
Paths: actual day order (a start on every day), 10,000 iid shuffled days, 10,000 block-shuffled
(20-day blocks). Each day keeps all of its trades. Daily closes only (no intraday MLL / DLL path).
  .venv/bin/python scripts/sizing_compare.py
"""
import glob
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import polars as pl

sys.path.insert(0, str(Path(__file__).resolve().parent))
import portfolio_review as R
from portfolio_review import CANDS, calendar, load_trades, stats
from sizing_study import CORE, sizes_for

ROOT = Path(__file__).resolve().parents[2]
CANDS["ES mean-rev #8 (re-entry)"] = ("mr_es_8_reentry", "ES", "mean reversion", "S11")
BOOK = CORE + ["ES mean-rev #8 (re-entry)"]
BOT_ID = {"NQ open-sweep #64": "S2", "NQ noise-band #1": "S6", "NQ month-end #77": "S8", "ES BB-KC #271": "S7",
          "ES BB-KC #14": "S9", "RTY month-end #51": "S4", "GC open-sweep #7": "S10", "ES mean-rev #8 (re-entry)": "S11"}
PV = {"NQ": 2.0, "ES": 5.0, "RTY": 5.0, "GC": 10.0}
CAL_END = "2024-12-31"
N_PATHS, HORIZON, BLOCK, SEED = 10_000, 500, 20, 11
BUFFER = 250.0
MODELS = {"standard 50K": (3000.0, 2000.0, True), "static $4k/$2k": (4000.0, 2000.0, False)}

T = load_trades()
D = calendar(T)


def bot_book(names):
    allt = pd.concat([T[n] for n in names], ignore_index=True).sort_values(["entry_ts", "strategy"]).reset_index(drop=True)
    keep = np.zeros(len(allt), bool)
    open_ = []
    for i, r in enumerate(allt.itertuples(index=False)):
        open_ = [o for o in open_ if o[0] > r.entry_ts]
        if any(m == r.market for _, m, _ in open_) or any({m, r.market} == {"ES", "NQ"} and s != r.side for _, m, s in open_):
            continue
        keep[i] = True
        open_.append((r.exit_end, r.market, r.side))
    return allt[keep].reset_index(drop=True)


def raw_prices(market):
    fs = sorted(glob.glob(str(ROOT / f"mean-reversion-backtest/data/clean/symbol={market}/timeframe=1min/year=*/month=*/part-0.parquet")))
    df = pl.concat([pl.read_parquet(f, columns=["bar_open_ts", "open", "price_adjustment"]) for f in fs]).sort("bar_open_ts")
    return pd.Series((df["open"] - df["price_adjustment"]).to_numpy(), index=pd.DatetimeIndex(df["bar_open_ts"].dt.replace_time_zone(None).to_numpy()))


book = bot_book(BOOK)
book = book[book.session.isin(D)].reset_index(drop=True)
px = {m: raw_prices(m) for m in book.market.unique()}
book["notional"] = [px[m].asof(t) * PV[m] for m, t in zip(book.market, book.entry_ts)]
book["loss_pct"] = (-book.pnl_micro / book.notional).where(book.pnl_micro < 0)
cal = book[book.entry_ts <= CAL_END]
P90 = {n: cal.loc[cal.strategy == n, "loss_pct"].quantile(0.90) for n in BOOK}
MAX = {n: cal.loc[cal.strategy == n, "loss_pct"].max() for n in BOOK}
P75 = {n: cal.loc[cal.strategy == n, "loss_pct"].quantile(0.75) for n in BOOK}
book["p90_usd"] = book.notional * book.strategy.map(P90)       # p90 loss $ per micro at this entry
book["max_usd"] = book.notional * book.strategy.map(MAX)
book["p75_usd"] = book.notional * book.strategy.map(P75)

# ---- static per-trade sizes
size = {"A 1 micro each": np.ones(len(book))}
size["B p90 loss = $400"] = np.clip(np.round(400 / book.p90_usd), 1, 20).to_numpy()
size["C max loss = $400"] = np.clip(np.round(400 / book.max_usd), 1, 20).to_numpy()
size["G p75 loss = $500"] = np.clip(np.round(500 / book.p75_usd), 1, 20).to_numpy()
size["H p90 loss = $800"] = np.clip(np.round(800 / book.p90_usd), 1, 20).to_numpy()

# D / E: walk-forward monthly from the 1-micro daily P&L per strategy
K = book.pivot_table(index="session", columns="strategy", values="pnl_micro", aggfunc="sum").reindex(D).fillna(0.0)[BOOK]
b_unr = (book.pnl_micro * (400 / book.p90_usd)).groupby(book.session).sum().reindex(D, fill_value=0.0)
VOL = float(b_unr[:CAL_END].std())
months = pd.Series(D, index=D).groupby([D.year, D.month]).first()
for lab, rule in (("D inverse volatility", "invvol"), ("E Sharpe-tilted risk", "sharpe")):
    rows = {}
    for first in months[months >= pd.Timestamp("2018-07-01")]:
        hist = K[K.index < first]
        rows[first] = sizes_for(rule, hist, VOL)
    S = pd.DataFrame(rows).T.reindex(D).ffill().fillna(1.0)
    size[lab] = np.array([S.at[s, n] for s, n in zip(book.session, book.strategy)], float)
STATIC = list(size)
F_LAB = "F cushion-scaled p90 (20% of cushion)"
ALL = STATIC + [F_LAB]
ONLY = sys.argv[1].split(",") if len(sys.argv) > 1 else None     # e.g. B,C,G,H
if ONLY:
    ALL = [k for k in ALL if k[0] in ONLY]

# ---- per-day trade arrays (padded) for the path simulator
days = list(D)
di = {d: i for i, d in enumerate(days)}
book["di"] = book.session.map(di)
J = int(book.groupby("di").size().max())
nd = len(days)
PNL = np.zeros((nd, J)); REF = np.full((nd, J), np.inf); SZ = {k: np.zeros((nd, J)) for k in STATIC}
slot = book.groupby("di").cumcount().to_numpy()
PNL[book.di, slot] = book.pnl_micro
REF[book.di, slot] = book.p90_usd
for k in STATIC:
    SZ[k][book.di, slot] = size[k]
DAY = {k: (PNL * SZ[k]).sum(1) for k in STATIC}


def day_pnl_F(idx, cushion):
    s = np.clip(np.round(0.20 * cushion[:, None] / REF[idx]), 1, 20)
    return (s * PNL[idx]).sum(1)


def simulate(idx_paths: np.ndarray, tech: str, model: str):
    """idx_paths: (paths, H) day indices (-1 = data ended). Returns outcome arrays."""
    target, mll, trailing = MODELS[model]
    n, H = idx_paths.shape
    bal = np.zeros(n); peak = np.zeros(n); best = np.zeros(n)
    done = np.zeros(n, bool); out = np.full(n, 0); t_end = np.full(n, H)
    neg1k = np.zeros(n, bool)
    for t in range(H):
        live = ~done & (idx_paths[:, t] >= 0)
        if not live.any():
            break
        ix = idx_paths[live, t]
        floor_now = (np.minimum(peak[live] - mll, 0.0) if trailing else np.full(live.sum(), -mll))
        if tech == F_LAB:
            dp = day_pnl_F(ix, np.maximum(bal[live] - floor_now, 0.0))
        else:
            dp = DAY[tech][ix]
        bal[live] += dp
        best[live] = np.maximum(best[live], dp)
        neg1k[live] |= dp < -1000
        if trailing:
            peak[live] = np.maximum(peak[live], bal[live])
        floor = np.minimum(peak - mll, 0.0) if trailing else np.full(n, -mll)
        fail = live & (bal <= floor + BUFFER)
        ok = live & ~fail & (bal >= target) & (best <= 0.5 * bal)
        out[fail], out[ok] = -1, 1
        t_end[fail | ok] = t + 1
        done |= fail | ok
    unfinished = ~done
    return out, t_end, unfinished, neg1k


def paths_iid(rng):
    return rng.integers(0, nd, size=(N_PATHS, HORIZON))


def paths_block(rng):
    nb = HORIZON // BLOCK + 1
    starts = rng.integers(0, nd - BLOCK, size=(N_PATHS, nb))
    return (starts[:, :, None] + np.arange(BLOCK)[None, None, :]).reshape(N_PATHS, -1)[:, :HORIZON]


def paths_actual():
    s = np.arange(nd)[:, None] + np.arange(HORIZON)[None, :]
    return np.where(s < nd, s, -1)


def summarize(out, t_end, unf, neg1k, actual=False):
    fin = ~unf
    p = out == 1
    if actual:            # starts that ran out of data before finishing are dropped
        base = fin
    else:
        base = np.ones(len(out), bool)
    n = base.sum()
    return {"pass": p[base].sum() / n, "fail": (out == -1)[base].sum() / n, "unfinished": (unf & base).sum() / n,
            "mean days to pass": t_end[p].mean() if p.any() else np.nan, "median days to pass": np.median(t_end[p]) if p.any() else np.nan,
            "mean days to fail": t_end[out == -1].mean() if (out == -1).any() else np.nan,
            "a day < -$1k before the end": (neg1k & base).sum() / n}


rng = np.random.default_rng(SEED)
P = {"actual order": paths_actual(), "shuffled days": paths_iid(rng), "shuffled 20-day blocks": paths_block(rng)}
res = []
for tech in ALL:
    for model in MODELS:
        for pk, pp in P.items():
            s = summarize(*simulate(pp, tech, model), actual=(pk == "actual order"))
            res.append({"technique": tech, "combine": model, "paths": pk, **s})
R_ = pd.DataFrame(res)

# ---- whole-history stats per technique (F at the start cushion: $400 -> same as B on day 1; shown as B)
hist = []
for tech in [k for k in STATIC if k in ALL]:
    d = pd.Series(DAY[tech], index=D)
    s, h = stats(d), stats(d["2025":])
    hist.append({"technique": tech, "$ per year": round(s["per_year"]), "Sharpe": round(s["sharpe"], 2), "max DD": round(s["max_dd"]),
                 "worst day": round(s["worst_day"]), "days < -$850": int((d < -850).sum()), "2025-26 $/yr": round(h["per_year"]),
                 "2025-26 max DD": round(h["max_dd"]), "avg micros/trade": round(float(np.mean(size[tech])), 2)})
H_ = pd.DataFrame(hist).set_index("technique")

# today's sizes (B, C at the 25 Nov 2026 close; D, E at the latest month)
now = {"NQ": 26396.0, "ES": 7249.0, "RTY": 2722.1, "GC": 3621.0}
tab = []
last_m = months.iloc[-1]
SD = {lab: sizes_for(rule, K[K.index < last_m], VOL) for lab, rule in (("D", "invvol"), ("E", "sharpe"))}
for n in BOOK:
    m = book.loc[book.strategy == n, "market"].iloc[0]
    nt = now[m] * PV[m]
    tab.append({"strategy": f"{BOT_ID[n]} {n}", "p90 loss $/micro": round(P90[n] * nt), "max loss $/micro": round(MAX[n] * nt),
                "A": 1, "B": int(np.clip(round(400 / (P90[n] * nt)), 1, 20)), "C": int(np.clip(round(400 / (MAX[n] * nt)), 1, 20)),
                "G": int(np.clip(round(500 / (P75[n] * nt)), 1, 20)), "H": int(np.clip(round(800 / (P90[n] * nt)), 1, 20)),
                "D": int(SD["D"][n]), "E": int(SD["E"][n]),
                "F at $2k cushion / $4k / $6k": "/".join(str(int(np.clip(round(0.2 * c / (P90[n] * nt)), 1, 20))) for c in (2000, 4000, 6000))})
S_ = pd.DataFrame(tab).set_index("strategy")
pd.set_option("display.width", 250)
print(f"Book daily volatility target for D/E (= B's 2018-24 std): ${VOL:,.0f}")
print("\nMicros per trade at today's prices:\n", S_.to_string())
print("\nWhole history, 2018 - Oct 2026:\n", H_.to_string())
for model in MODELS:
    t = R_[R_["combine"] == model].copy()
    t["cell"] = [f"{p:.0%} ({m:.0f}d)" for p, m in zip(t["pass"], t["mean days to pass"])]
    print(f"\n{model}: pass rate (mean trading days to pass)")
    print(t.pivot(index="technique", columns="paths", values="cell").to_string())
    t2 = t[t.paths == "shuffled days"].set_index("technique")[["pass", "fail", "unfinished", "median days to pass", "mean days to fail", "a day < -$1k before the end"]]
    print(f"{model}, shuffled days detail:\n", t2.round(3).to_string())
suffix = "_" + "".join(ONLY) if ONLY else ""
R_.to_csv(R.ROOT / f"sizing_compare_results{suffix}.csv", index=False)
H_.to_csv(R.ROOT / "sizing_compare_history.csv")
S_.to_csv(R.ROOT / "sizing_compare_sizes.csv")
