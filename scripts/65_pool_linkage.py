"""Raw vs validated registry linkage on the registry-era pools (real searches + AI-written-search pools).
Raw link = NCT from PubMed's field, the paper's text, or the local CT.gov file's publication list. Validated = scripts/64 rules
(registry_link.classify_link) using CT.gov API v2 citation types, cached in data/raw/ctgov_api_cache.jsonl (resumable).
Usage: python scripts/65_pool_linkage.py [--count-only]   Writes outputs/pool_linkage.json"""
import json, re, sys, time
from pathlib import Path
import pandas as pd, requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from cardiotitan import pubmed, registry_link as rl  # noqa: E402

POOLS = ["real", "u", "u2", "ab4"]
CACHE = ROOT / "data/raw/ctgov_api_cache.jsonl"


def load_cache():
    c = {}
    if CACHE.exists():
        for l in CACHE.read_text(encoding="utf-8").splitlines():
            r = json.loads(l); c[r["nct"]] = r["payload"]
    return c


def fetch(nct, cache):
    for attempt in range(5):
        try:
            r = requests.get(f"https://clinicaltrials.gov/api/v2/studies/{nct}", params={"format": "json"}, timeout=30, headers={"User-Agent": "research-screening-client"})
            if r.status_code == 200:
                j = r.json(); cache[nct] = j
                with open(CACHE, "a", encoding="utf-8") as f: f.write(json.dumps({"nct": nct, "payload": j}, ensure_ascii=False) + "\n")
                return j
            if r.status_code == 404:
                cache[nct] = None; return None
        except requests.RequestException:
            pass
        time.sleep(2 ** attempt)
    raise RuntimeError(f"CT.gov API failed for {nct}")


def main(count_only):
    rev, start = {}, {}
    with open(ROOT / "data/raw/ctgov_cardio.jsonl", encoding="utf-8") as f:
        for l in f:
            r = json.loads(l); sd = (r.get("start") or "")[:4]; start[r["nct_id"]] = int(sd) if sd.isdigit() else None
            for p in r.get("pmids") or []: rev.setdefault(str(p), set()).add(r["nct_id"])
    pc = pubmed.Cache(ROOT / "data/raw" / pubmed.CACHE_FILE)
    rows = []
    for tag in POOLS:
        P = pd.read_parquet(ROOT / f"data/processed/pools_{tag}.parquet")
        recs = pubmed.fetch_records([str(p) for p in P.pmid], pc)
        for r in P.itertuples():
            p = str(r.pmid); rec = recs.get(p)
            stated = set(rec["nct"]) if rec else set()
            stated |= set(re.findall(r"NCT\d{8}", f"{r.title} {r.abstract}"))
            year = int(rec["year"]) if rec and str(rec["year"]).isdigit() else None
            for n in sorted((stated | rev.get(p, set())) & set(start)):
                rows.append(dict(pool=tag, pmid=p, label=int(r.label), nct=n, stated=n in stated, in_reflist=n in rev.get(p, set()), pub=year, start=start[n]))
    D = pd.DataFrame(rows)
    need = sorted(set(D[~D.stated].nct) | set(D[D.stated].nct))
    print("pool records", sum(len(pd.read_parquet(ROOT / f'data/processed/pools_{t}.parquet')) for t in POOLS), "| raw record-NCT pairs", len(D),
          "| records with a raw link", D.groupby(["pool", "pmid"]).ngroups, "| distinct NCTs", len(need))
    if count_only: return
    cache = load_cache(); todo = [n for n in need if n not in cache]; print("API calls needed", len(todo), flush=True)
    for i, n in enumerate(todo):
        fetch(n, cache); time.sleep(0.35)
        if i % 100 == 0: print(i, flush=True)
    cls, types = [], []
    for r in D.itertuples():
        j = cache.get(r.nct); ty = []
        if j:
            ty = [x.get("type") for x in j.get("protocolSection", {}).get("referencesModule", {}).get("references", []) if x.get("pmid") == r.pmid]
        cls.append(rl.classify_link(r.pub, r.start, ty, r.stated)); types.append(",".join(sorted(set(ty))))
    D["cls"], D["types"] = cls, types
    D.to_csv(ROOT / "outputs/pool_linkage_pairs.csv", index=False)
    best = D.assign(rank=D.cls.map({"validated": 0, "suspect": 1, "reject": 2})).sort_values("rank").drop_duplicates(["pool", "pmid"])
    tot = {t: len(pd.read_parquet(ROOT / f"data/processed/pools_{t}.parquet")) for t in POOLS}
    out = {}
    for t in POOLS:
        b = best[best.pool == t]; P = pd.read_parquet(ROOT / f"data/processed/pools_{t}.parquet")
        out[t] = dict(records=tot[t], raw_linked=int(D[D.pool == t].pmid.nunique()), validated=int((b.cls == "validated").sum()), suspect=int((b.cls == "suspect").sum()),
                      positives=int(P.label.sum()), pos_raw=int(D[(D.pool == t) & (D.label == 1)].pmid.nunique()), pos_validated=int(((b.cls == "validated") & (b.label == 1)).sum()))
    (ROOT / "outputs/pool_linkage.json").write_text(json.dumps(out, indent=1), encoding="utf-8"); print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main("--count-only" in sys.argv)
