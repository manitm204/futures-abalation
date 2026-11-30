import sys, math, pickle, numpy as np, polars as pl
sys.path.insert(0,"scripts")
import run_rsi_holdout as h
q=h.q
res={}
for m in h.MARKETS:
    bars,_=h.load_all(m); q.MULT,q.TICK,_=q.SPECS[m]; data=q.RSIData(bars)
    L=np.empty(data.n,dtype=np.int64); p=0
    for e in data.day_end_idx: L[p:e+1]=e; p=e+1
    days=[str(d) for d in data.days]; pos={d:i for i,d in enumerate(days)}
    cs=pl.read_csv(h.OUT/f"{m}_quick_results.csv")
    seen={}
    for r in cs.iter_rows(named=True):
        tr=q.simulate(data,h.cfg_from(r,m),L)
        v=np.zeros(len(days))
        for d,pnl,*_ in tr: v[pos[str(d)]]+=pnl
        res[(m,r["config_id"])]=dict(daily=v,n=len(tr),row=r)
    res[(m,"_days")]=days
    # buy and hold
    first=np.concatenate([[0],data.day_end_idx[:-1]+1])
    res[(m,"_bh")]=(data.close[data.day_end_idx]-q.TICK-(data.open[first]+q.TICK))*q.MULT-2*q.COMM
    print(m,len(days),"days",flush=True)
pickle.dump(res,open(h.OUT/"full_daily.pkl","wb"))
