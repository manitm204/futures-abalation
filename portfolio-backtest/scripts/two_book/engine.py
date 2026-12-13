"""Joint simulation of two Topstep accounts.
In-account (bot rules, stacking off): one open trade per market; ES/NQ/YM never opposite each other.
Cross-account (Topstep hedging ban, tracked per trader): no opposite positions in correlated instruments
  across accounts. strict: ES/NQ/RTY/YM all correlated; same: same product only. GC independent.
  First come first served; a tie goes to account 1.
Eval (Topstep Labs $50K Static Drawdown): target $4,000 (raised to best day / 0.55 when the best day > 55%),
  static MLL $2,000 (fail when realized balance <= -2000 + buffer at any trade exit), bot daily stop -$850
  (no new entries after), DLL $1,000 (day loss capped there), 90-day lifespan (expire = not passed).
"""
import numpy as np, pandas as pd
from cands import C
EQ_IN = {"ES", "NQ", "YM"}; EQ_X = {"ES", "NQ", "RTY", "YM"}

def joint(T, books, sizes, cross="strict"):
    """books: list of lists of strategy ids (one per account). Returns list of kept-trade frames."""
    parts = []
    for a, ids in enumerate(books):
        for c in ids:
            t = T[c].copy(); t["acct"] = a; t["pnl"] = t.pnl_micro * sizes[a][c]; parts.append(t)
    allt = pd.concat(parts, ignore_index=True).sort_values(["entry_ts", "acct"]).reset_index(drop=True)
    E, X, M, SD, A = allt.entry_ts.values, allt.exit_end.values, allt.market.values, allt.side.values, allt.acct.values
    keep = np.zeros(len(allt), bool); open_ = []
    for i in range(len(allt)):
        open_ = [o for o in open_ if o[0] > E[i]]
        ok = True
        for (_x, m, s, a) in open_:
            if a == A[i]:
                if m == M[i] or (s != SD[i] and m in EQ_IN and M[i] in EQ_IN): ok = False; break
            else:
                if s != SD[i] and (m == M[i] or (cross == "strict" and m in EQ_X and M[i] in EQ_X)): ok = False; break
        if ok:
            keep[i] = True; open_.append((X[i], M[i], SD[i], A[i]))
    k = allt[keep]
    return [k[k.acct == a].drop(columns="acct") for a in range(len(books))], allt[~keep]

def day_table(k, D, stop=850, dll=1000):
    """Per day: P&L after the bot stop / DLL cap, and the lowest realized intraday cumulative."""
    pnl = np.zeros(len(D)); lo = np.zeros(len(D)); pos = {d: i for i, d in enumerate(D)}
    for s, g in k.groupby("session"):
        if s not in pos: continue
        g = g.sort_values("exit_end"); cum = 0.0; mn = 0.0; stop_t = None
        for e, x, p in zip(g.entry_ts.values, g.exit_end.values, g.pnl.values):
            if stop_t is not None and e >= stop_t: continue
            cum += p; mn = min(mn, cum)
            if cum <= -stop and stop_t is None: stop_t = x
        cum = max(cum, -dll); mn = max(mn, -dll)
        pnl[pos[s]] = cum; lo[pos[s]] = mn
    return pnl, lo

def evals(pnl, lo, D, target=4000, mll=2000, buffer=250, life_days=90, cons=0.55):
    """Outcome for a combine started on every day: (code, trading days) code 1 pass, -1 fail, 0 expired, None = runs past data."""
    n = len(D); dn = D.values.astype("datetime64[D]"); out = []
    floor = -mll + buffer
    for s in range(n):
        end = dn[s] + np.timedelta64(life_days, "D")
        if end > dn[-1]: out.append((None, 0)); continue
        bal = 0.0; best = 0.0; res = (0, 0)
        for j in range(s, n):
            if dn[j] >= end: res = (0, j - s); break
            if bal + lo[j] <= floor: res = (-1, j - s + 1); break
            bal += pnl[j]; best = max(best, pnl[j])
            if bal <= floor: res = (-1, j - s + 1); break
            if bal >= max(target, best / cons): res = (1, j - s + 1); break
        out.append(res)
    return out
