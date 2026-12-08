"""Addendum 2 of pre-registration AD: true-update check. For reviews titled 'update', find the predecessor (>=3 shared included PMIDs, shared/len(prior list) >= 0.5), extract its search date, and count the update's included trials as covered / new-after-search-year / missed.
Usage: python scripts/53_true_updates.py"""
import glob, io, json, sys, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT / "scripts"))
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
import importlib.util
spec = importlib.util.spec_from_file_location("aw", ROOT / "scripts/52_update_window.py")
src = (ROOT / "scripts/52_update_window.py").read_text(encoding="utf-8").split("revs = {}")[0].replace("Path(__file__).resolve().parents[1]", "ROOT_PLACEHOLDER")
src = chr(10).join(l for l in src.splitlines() if "sys.stdout = io.TextIOWrapper" not in l)
ns = {}; exec(src.replace("ROOT_PLACEHOLDER", repr(ROOT)).replace("ROOT = " + repr(ROOT), "ROOT = Path(r'" + str(ROOT) + "')"), ns)
search_date = ns["search_date"]
from cardiotitan import pubmed  # noqa: E402
revs = {}
for f in glob.glob(str(ROOT / "data/processed/pmc_reviews*.json")) + [str(ROOT / f"data/processed/{n}") for n in ("u_reviews.json", "u2_reviews.json", "ab_reviews.json")]:
    try:
        for r in json.loads(Path(f).read_text(encoding="utf-8")): revs.setdefault(r["review_id"], r)
    except Exception: pass
cache = pubmed.Cache(ROOT / "data/raw" / pubmed.CACHE_FILE)
tot = dict(n=0, cov=0, new=0, miss=0); rows = []
for rid, T in revs.items():
    if "update" not in T["review_title"].lower() or not str(T["review_year"]).isdigit(): continue
    ty = int(T["review_year"]); tp = set(map(str, T["pmids"])); best = None
    for cid, c in revs.items():
        if cid == rid or not str(c["review_year"]).isdigit() or int(c["review_year"]) > ty: continue
        cp = set(map(str, c["pmids"])); sh = len(tp & cp)
        if sh >= 3 and sh / max(1, len(cp)) >= 0.5 and (best is None or (sh, int(c["review_year"])) > (best[1], best[2])): best = (cid, sh, int(c["review_year"]), len(cp))
    if best is None: rows.append(dict(review=rid, prior=None)); continue
    cid, sh, cy, cl = best; sd = search_date(cid, cy)
    if sd is None: rows.append(dict(review=rid, prior=cid, note="no search date")); continue
    recs = pubmed.fetch_records(sorted(tp), cache); covered = set(map(str, revs[cid]["pmids"]))
    cov = new = miss = 0
    for p in tp:
        y = recs.get(p, {}).get("year"); y = int(y) if str(y).isdigit() else None
        if p in covered: cov += 1
        elif y is not None and y >= sd[0]: new += 1
        else: miss += 1
    rows.append(dict(review=rid, prior=cid, shared=sh, prior_list=cl, search=f"{sd[0]}-{sd[1]:02d}", includes=len(tp), covered=cov, new_after=new, missed_before=miss, recoverable=round((cov + new) / len(tp), 3)))
    tot["n"] += len(tp); tot["cov"] += cov; tot["new"] += new; tot["miss"] += miss
for r in rows: print(r)
if tot["n"]: print(dict(pairs=sum(1 for r in rows if r.get("recoverable") is not None), includes=tot["n"], covered=tot["cov"], new_after=tot["new"], missed_before=tot["miss"], recoverable_share=round((tot["cov"] + tot["new"]) / tot["n"], 4)))
(ROOT / "outputs/ad_true_updates.json").write_text(json.dumps(dict(rows=rows, totals=tot), indent=1), encoding="utf-8")
