# Sensitivity: pooled B+C+D+E recall counting each PubMed record once (a study included in several reviews/runs is one unit).
# Usage: python -X utf8 pooled_unique.py <copy> pooled_posthoc.py
import sys
exec(open(sys.argv[2]).read().split("def summ")[0])
al4 = pd.concat([runs[x].assign(run=x) for x in "BCDE"]); inc = al4[al4.label == 1]
g = inc.assign(miss=inc.s < 25).groupby("pmid").miss.agg(["any", "all", "size"])
print("include rows", len(inc), "unique PMIDs", len(g), "rows on PMIDs appearing more than once", int((g["size"] > 1).sum()))
print("PMIDs missed in at least one review:", int(g["any"].sum()), " missed in every review:", int(g["all"].sum()))
for nm, col in (("missed in any", "any"), ("missed in all", "all")):
    k = int(g[col].sum()); n = len(g); print(f"unique-PMID recall ({nm}): {n-k}/{n} = {100*(1-k/n):.2f}% Wilson {wil(n-k,n)}")
