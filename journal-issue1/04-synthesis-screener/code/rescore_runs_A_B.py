# Re-score runs A and B with scores keyed on (review, PMID) instead of PMID alone; everything else as in scripts/17 and 23.
import json, glob, re, sys, math, importlib.util
from collections import Counter
from pathlib import Path
import numpy as np, pandas as pd
W=Path(sys.argv[1]); R=W/"data/raw/runs"; out={}
def wil(k,n,z=1.959964):
    p=k/n; d=1+z*z/n; c=(p+z*z/(2*n))/d; h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d; return [c-h,c+h]
def load(name, trunc=False):
    d=R/name; key=pd.read_csv(d/"key_DO_NOT_READ.csv",dtype={"pmid":str}); by={r:set(g.pmid) for r,g in key.groupby("rid")}; rows=[]
    for f in sorted(glob.glob(str(d/"out_*.json"))):
        i=re.search(r"out_(\d+)",f).group(1)
        if trunc and (d/f"trunc_out_{i}.json").exists(): f=str(d/f"trunc_out_{i}.json")
        o=json.load(open(f,encoding="utf-8")); pm={r["pmid"] for r in json.load(open(d/f"in_{i}.json",encoding="utf-8"))["records"]}
        assert set(o)==pm
        c=[r for r,s in by.items() if pm<=s]; assert len(c)==1
        rows+=[dict(batch=i,rid=c[0],pmid=k,s=float(v[0]),why=str(v[1]).strip().lower()) for k,v in o.items()]
    m=pd.DataFrame(rows).merge(key[["rid","pmid","label"]],on=["rid","pmid"]); assert len(m)==len(key)
    return m
corpus=pd.read_parquet(W/"data/processed/corpus.parquet",columns=["review_id","pmid","split_key"])
full=corpus.groupby("review_id").size().to_dict()
for tr in (False,True):
  m=load("llm_sealed",tr)
  for t in (25,30):
    y,s=m.label.values,m.s.values; th=tn=0; per=[]
    for rid,g in m.groupby("rid"):
        gy,gs=g.label.values,g.s.values; pos=int(gy.sum()); neg=int((gy==0).sum()); mi=int(((gs<t)&(gy==1)).sum()); sp=float((gs[gy==0]<t).mean()) if neg else float("nan")
        n=full[rid]; h=(pos-mi)+(0 if neg==0 else (1-sp)*max(0,n-pos))+np.ceil(0.002*n); th+=h; tn+=n
        per.append(dict(rid=rid,pos=pos,missed=mi,spec=sp,neg=neg,full=n,share=h/n))
    mi=int(((s<t)&(y==1)).sum()); npos=int(y.sum()); nneg=int((y==0).sum()); tneg=int(((s<t)&(y==0)).sum())
    k=f"A_{'trunc' if tr else 'faithful'}_{t}"
    out[k]=dict(records=len(m),includes=npos,missed=mi,recall=1-mi/npos,ci=wil(npos-mi,npos),neg=nneg,excluded_neg=tneg,spec=tneg/nneg,spec_ci=wil(tneg,nneg),
        human_share=th/tn,macro=float(np.mean([1-r['missed']/r['pos'] for r in per])),ge95=sum(1-r['missed']/r['pos']>=.95 for r in per),reviews=len(per),per=per)
    if not tr: print(k,{a:b for a,b in out[k].items() if a!='per'})
    else: print(k,{a:b for a,b in out[k].items() if a!='per'})
print("clusters (split_key) among sealed A reviews:", corpus[corpus.review_id.isin(load('llm_sealed').rid)].split_key.nunique())
m=load("pool_sealed"); t=25
inc=m[m.label==1]; neg=m[m.label==0]; mi=int((inc.s<t).sum()); sp=(neg.s<t).mean()
per=[dict(rid=r,pos=int(g.label.sum()),missed=int(((g.s<t)&(g.label==1)).sum()),spec=float((g[g.label==0].s<t).mean())) for r,g in m.groupby("rid")]
rec=1-mi/len(inc); reads=1000*(0.02*rec+0.98*(1-sp)+0.002)
spread=[1000*(0.02*(1-r['missed']/r['pos'])+0.98*(1-r['spec'])+0.002) for r in per]
out["B"]=dict(records=len(m),includes=len(inc),missed=mi,recall=rec,ci=wil(len(inc)-mi,len(inc)),neg=len(neg),excluded_neg=int((neg.s<t).sum()),spec=sp,spec_ci=wil(int((neg.s<t).sum()),len(neg)),
 reads_per_1000=reads,macro=float(np.mean([1-r['missed']/r['pos'] for r in per])),ge95=sum(1-r['missed']/r['pos']>=.95 for r in per),median=float(np.median(spread)),q=[float(np.percentile(spread,25)),float(np.percentile(spread,75)),max(spread)],per=per)
print("B",{a:b for a,b in out["B"].items() if a!='per'})
# bulk labelling
bulk=0; nb=0; flagged=[]; m["bulk"]=False
for b,g in m.groupby("batch"):
    (sv,wv),c=Counter(zip(g.s,g.why)).most_common(1)[0]
    if c/len(g)>=0.6:
        nb+=1; idx=g[(g.s==sv)&(g.why==wv)].index; m.loc[idx,"bulk"]=True
print("bulk batches",nb,"of",m.batch.nunique(),"records",int(m.bulk.sum()),"includes bulk",int((m.bulk&(m.label==1)).sum()))
nn=m[(~m.bulk)&(m.label==0)]; print("individually judged negatives",len(nn),"passed",int((nn.s>=25).sum()),"spec",(nn.s<25).mean(),"reads/1000",1000*(0.02*rec+0.98*(1-(nn.s<25).mean())+0.002))
json.dump(out,open(W/"corrected_AB.json","w"),indent=1,default=float)
