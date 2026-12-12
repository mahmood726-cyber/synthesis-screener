import json,glob,re,math,sys
exec(open(sys.argv[2]).read().split("def summ")[0])
def p(n,df):
    inc=df[df.label==1];neg=df[df.label==0];tp=int((inc.s>=25).sum());tn=int((neg.s<25).sum())
    pr=df.assign(k=df.s>=25)[df.label==1].groupby("rid").k.mean()
    print(n,"records",len(df),"inc",len(inc),"kept",tp,wil(tp,len(inc)),"neg",len(neg),"excl",tn,round(100*tn/len(neg),2),wil(tn,len(neg)),"reviews",df.rid.nunique(),"ge95",int((pr>=.95).sum()),"macro",round(100*pr.mean(),2))
for k,v in runs.items(): p(k,v)
p("Cfresh_B",load(R/"fresh_B"))
