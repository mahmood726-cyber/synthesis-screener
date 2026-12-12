import json, glob, re, math, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import beta
W = Path(sys.argv[1]); R = W/"data/raw/runs"
def load(d):
    key = pd.read_csv(d/"key_DO_NOT_READ.csv", dtype={"pmid":str})
    by = {r:set(g.pmid) for r,g in key.groupby("rid")} if "rid" in key else None
    rows=[]
    for f in sorted(glob.glob(str(d/"out_*.json"))):
        i = re.search(r"out_(\d+)",f).group(1); o=json.load(open(f,encoding="utf-8"))
        pm={r["pmid"] for r in json.load(open(d/f"in_{i}.json",encoding="utf-8"))["records"]}
        assert set(o)==pm
        rid=[r for r,s in by.items() if pm<=s][0]
        rows+=[dict(rid=rid,pmid=k,s=float(v[0])) for k,v in o.items()]
    return pd.DataFrame(rows).merge(key[["rid","pmid","label"]],on=["rid","pmid"])
def wil(k,n,z=1.959964):
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d; return (round(100*(c-h),1), round(100*(c+h),1))
runs={"B":load(R/"pool_sealed"),"C":load(R/"fresh_A"),"D":load(R/"pmc_strict"),"E":load(R/"real_search")}
def summ(name,df):
    inc=df[df.label==1]; n=len(inc); m=int((inc.s<25).sum())
    g=inc.assign(k=inc.s>=25).groupby("rid").k.agg(["sum","size"])
    rng=np.random.default_rng(0); idx=rng.integers(0,len(g),(20000,len(g)))
    b=g["sum"].values[idx].sum(1)/g["size"].values[idx].sum(1)
    print(f"{name}: includes {n} missed {m} recall {100*(1-m/n):.2f} wilson {wil(n-m,n)} clusterboot {np.round(100*np.quantile(b,[.025,.975]),1)} reviews {len(g)} uniquePMID {inc.pmid.nunique()}")
for k,v in runs.items():
    summ(k+" all labels",v)
    summ(k+" PMC-table only",v[v.rid.str.startswith("PMC")])
    c=v[(~v.rid.str.startswith("PMC"))&(v.label==1)]
    print("   cochrane-matched includes",len(c),"missed",int((c.s<25).sum()))
al=pd.concat([runs["B"],runs["C"],runs["D"]])
summ("POOL B+C+D all labels (as pre-specified labels)",al)
al4=pd.concat([runs[x] for x in "BCDE"])
summ("POOL B+C+D+E all labels",al4)
summ("POOL B+C+D+E PMC only (the 752)",al4[al4.rid.str.startswith("PMC")])
summ("POOL B+C+D PMC only",al[al.rid.str.startswith("PMC")])
print("reviews overlap between runs:")
for a in "BCDE":
    for b in "BCDE":
        if a<b: 
            ra,rb=set(runs[a].rid),set(runs[b].rid); pa=set(runs[a][runs[a].label==1].pmid); pb=set(runs[b][runs[b].label==1].pmid)
            print(a,b,"reviews",len(ra&rb),"include pmids",len(pa&pb))
print("total unique reviews B-E",len(set(al4.rid)),"records",len(al4))
