# Development reviews: compare scoring keyed on PMID alone (as scripts/16) with scoring keyed on (review, PMID).
# Usage: python -X utf8 rescore_dev_cutoff.py <copy-of-working-folder>   (needs data/raw/runs/llm_dev with key, in_*.json, out_*.json)
import json, glob, re, sys
from pathlib import Path
import pandas as pd
d = Path(sys.argv[1]) / "data/raw/runs/llm_dev"
key = pd.read_csv(d / "key_DO_NOT_READ.csv", dtype={"pmid": str})
rc = "rid" if "rid" in key.columns else "review"
by = {r: set(g.pmid) for r, g in key.groupby(rc)}
old, rows = {}, []
for f in sorted(glob.glob(str(d / "out_*.json"))):
    i = re.search(r"out_(\d+)", f).group(1)
    o = json.load(open(f, encoding="utf-8"))
    pm = {r["pmid"] for r in json.load(open(d / f"in_{i}.json", encoding="utf-8"))["records"]}
    assert set(o) == pm, f
    c = [r for r, s in by.items() if pm <= s]
    assert len(c) >= 1, f
    old.update({str(k): float(v[0] if isinstance(v, list) else v) for k, v in o.items()})
    rows += [dict(rid=c[0], pmid=str(k), s=float(v[0] if isinstance(v, list) else v)) for k, v in o.items()]
new = pd.DataFrame(rows).merge(key[[rc, "pmid", "label"]].rename(columns={rc: "rid"}), on=["rid", "pmid"])
k = key[key.pmid.isin(old)].copy(); k["s"] = k.pmid.map(old)
print("reviews", key[rc].nunique(), "records", len(key), "PMID-only scored", len(k), "review+PMID scored", len(new),
      "includes", int(new.label.sum()), "PMIDs shared by >1 review", int((key.groupby("pmid")[rc].nunique() > 1).sum()))
for t in (15, 20, 25, 30, 35, 40):
    r = []
    for nm, df in (("PMID-only", k), ("review+PMID", new)):
        y, s = df.label.values, df.s.values
        r.append(f"{nm}: missed {int(((s<t)&(y==1)).sum())}/{int(y.sum())} spec {(s[y==0]<t).mean():.3f}")
    print("cut-off", t, " | ".join(r))
