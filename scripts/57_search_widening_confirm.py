"""Pre-registration AH: similar-articles-100 widening on the reviews AG did not use. No AI.
Usage: python scripts/57_search_widening_confirm.py <llm_runs_dir>   Writes outputs/ah_report.json."""
import importlib.util, json, sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("s56", ROOT / "scripts/56_search_widening.py"); s56 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s56)
pubmed, s40 = s56.pubmed, s56.s40


def main(runs):
    cache = pubmed.Cache(ROOT / "data/raw" / pubmed.CACHE_FILE)
    used = {r["rid"] for r in json.loads((ROOT / "outputs/ag_report.json").read_text(encoding="utf-8"))["per_review"]}
    sv = pd.read_csv(ROOT / "outputs/ab_search_survey.csv")
    todo = sv[(sv.status == "ok") & ~sv.review_id.isin(used)]
    revs = {r["review_id"]: r for r in json.loads((ROOT / "data/processed/ab_reviews.json").read_text(encoding="utf-8"))}
    Q = json.loads((runs / "ab_search/queries.json").read_text(encoding="utf-8"))
    per = []
    for rid in todo.review_id:
        listed = [str(p) for p in revs[rid]["pmids"]]; recs = pubmed.fetch_records(listed, cache)
        pos = [p for p in listed if p in recs and set(recs[p]["ptypes"]) & s40.TRIAL and not set(recs[p]["ptypes"]) & s40.NOT_PRIMARY
               and str(recs[p]["year"]).isdigit() and int(recs[p]["year"]) >= 2016]
        years = [int(recs[p]["year"]) for p in pos]; maxdate = str((max(years) if years else 2026) + 1)
        v = cache.get_q(f"({Q[rid]}) AND ({s40.RCT_FILTER})|2016/01/01|{maxdate}|20000")
        assert v is not None, f"original search not in cache for {rid}"
        ids = set(v["ids"]); missed = {p for p in pos if p not in ids}; seeds = [p for p in pos if p in ids][:40]
        cands = {p for s in seeds for p in s56.neighbours(s, "sim", cache)[:100]} - ids
        added = cands & s56.within(cands, maxdate, cache) if cands else set()
        per.append(dict(rid=rid, hits=v["count"], seeds=len(seeds), missed=len(missed), recovered=len(added & missed), added=len(added)))
    t = {k: sum(r[k] for r in per) for k in ("hits", "seeds", "missed", "recovered", "added")}
    out = dict(reviews=len(per), **t, recovered_share=t["recovered"] / t["missed"] if t["missed"] else None, added_share=t["added"] / t["hits"],
               G1_pass=bool(t["missed"] and t["recovered"] / t["missed"] >= 0.5), G2_pass=bool(t["added"] / t["hits"] <= 0.20), per_review=per)
    (ROOT / "outputs/ah_report.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print({k: v for k, v in out.items() if k != "per_review"})
    print([(r["rid"], r["missed"], r["recovered"], r["seeds"]) for r in per if r["missed"]])


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
