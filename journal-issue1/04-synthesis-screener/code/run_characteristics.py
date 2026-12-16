# Run-level characteristics for STARD items 20/21 (reviews by source, includes per review, pool sizes).
# Usage: python -X utf8 run_characteristics.py <copy> pooled_posthoc.py
import sys
exec(open(sys.argv[2]).read().split("def summ")[0])
runs["A"] = load(R/"llm_sealed")
for k in "ABCDE":
    df = runs[k]; inc = df[df.label == 1]; per = inc.groupby("rid").size(); pool = df.groupby("rid").size()
    coch = sum(not r.startswith("PMC") for r in per.index)
    print(f"{k}: reviews {df.rid.nunique()} (Cochrane {coch}, PMC {df.rid.nunique()-coch}); records {len(df)}; unique PMIDs {df.pmid.nunique()}; includes {len(inc)}; includes/review median {per.median():.0f} (range {per.min()}-{per.max()}); records/review median {pool.median():.0f} (range {pool.min()}-{pool.max()})")
