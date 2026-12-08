"""Pre-registration AG: widen each AI-written search through PubMed links from the includes already found. No AI.
Usage: python scripts/56_search_widening.py <llm_runs_dir>   Writes outputs/ag_report.json."""
import collections, importlib.util, json, sys, time
from pathlib import Path
import numpy as np, pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from cardiotitan import pubmed  # noqa: E402


_STDOUTS = []          # each loaded script re-wraps stdout; a collected wrapper would close the console


def _load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"scripts/{name}.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    _STDOUTS.append(sys.stdout)
    return m


s51 = _load("51_active_learning_sim")
s40 = _load("40_fresh_pools")
SETS = {"u": ("u_reviews.json", "u_search"), "u2": ("u2_reviews.json", "u2_search"), "ab4": ("ab_reviews.json", "ab_search")}
LINKS = {"sim": ("pubmed_pubmed", "neighbor_score"), "refs": ("pubmed_pubmed_refs", "neighbor"), "cited": ("pubmed_pubmed_citedin", "neighbor")}
METHODS = {"primary": (("sim", 20), ("refs", None), ("cited", None)), "sim20": (("sim", 20),), "sim50": (("sim", 50),), "sim100": (("sim", 100),),
           "refs": (("refs", None),), "cited": (("cited", None),)}


def neighbours(pmid, kind, cache):
    """Linked PMIDs, best first for similar articles. An error payload raises; no links is a valid empty answer."""
    linkname, cmd = LINKS[kind]; key = f"elink|{linkname}|{pmid}"
    v = cache.get_q(key)
    if v is None:
        for attempt in range(6):                       # NCBI sometimes answers 200 with a garbled backend error
            text = pubmed._get("elink.fcgi", {"dbfrom": "pubmed", "db": "pubmed", "id": pmid, "cmd": cmd, "linkname": linkname, "retmode": "json"})
            try:
                j = json.loads(text)
            except json.JSONDecodeError:
                j = None
            if j and "ERROR" not in j and "linksets" in j and not any("ERROR" in s for s in j["linksets"]):
                break
            time.sleep(min(2 ** attempt, 30))
        else:
            raise pubmed.PubMedError(f"elink {linkname} {pmid} failed after 6 tries: {text[:200]!r}")
        links = [x for s in j["linksets"] for d in s.get("linksetdbs", []) if d["linkname"] == linkname for x in d["links"]]
        v = [str(x["id"] if isinstance(x, dict) else x) for x in links]
        cache.put_q(key, v)
    return [p for p in v if p != str(pmid)]


def within(pmids, maxdate, cache):
    """The subset of pmids that passes the same date window and RCT filter as the original search."""
    out, pmids = set(), sorted(pmids)
    for i in range(0, len(pmids), 400):
        ch = pmids[i:i + 400]
        term = "(" + " OR ".join(f"{p}[uid]" for p in ch) + f") AND ({s40.RCT_FILTER})"
        j = json.loads(pubmed._get("esearch.fcgi", {"db": "pubmed", "retmode": "json", "retmax": 1000, "datetype": "pdat", "mindate": "2016/01/01", "maxdate": maxdate},
                                   data={"term": term}))
        r = j.get("esearchresult", {})
        if "idlist" not in r or "ERROR" in r:
            raise pubmed.PubMedError(f"esearch uid filter failed: {str(j)[:200]}")
        out.update(r["idlist"])
    return out


def main(runs):
    cache = pubmed.Cache(ROOT / "data/raw" / pubmed.CACHE_FILE)
    tot = collections.defaultdict(collections.Counter); per = []
    for tag, (rev_file, qdir) in SETS.items():
        d, sv = s51.load(runs, tag)
        P = pd.read_parquet(ROOT / f"data/processed/pools_{tag}.parquet")
        revs = {r["review_id"]: r for r in json.loads((ROOT / "data/processed" / rev_file).read_text(encoding="utf-8"))}
        Q = json.loads((runs / qdir / "queries.json").read_text(encoding="utf-8"))
        for rid, g in d.groupby("rid"):
            listed = [str(p) for p in revs[rid]["pmids"]]; recs = pubmed.fetch_records(listed, cache)
            recent = [p for p in listed if p in recs and str(recs[p]["year"]).isdigit() and int(recs[p]["year"]) >= 2016]
            pos = [p for p in recent if set(recs[p]["ptypes"]) & s40.TRIAL and not set(recs[p]["ptypes"]) & s40.NOT_PRIMARY]
            years = [int(recs[p]["year"]) for p in pos]; maxdate = str((max(years) if years else 2026) + 1)
            key = f"({Q[rid]}) AND ({s40.RCT_FILTER})|2016/01/01|{maxdate}|20000"
            v = cache.get_q(key)
            assert v is not None, f"original search not in cache for {rid}"
            ids = set(v["ids"]); missed = [p for p in pos if p not in ids]; other = [p for p in recent if p not in pos]
            src = P[P.review_id == rid].sample(frac=1, random_state=0)           # same order as the loader
            assert list(src.label.astype(int)) == list(g.label), f"order mismatch {rid}"
            kept = ((g.A >= 25) | (g.B >= 25)).to_numpy()
            seeds = [str(p) for p, lab, k in zip(src.pmid, src.label, kept) if lab == 1 and k]
            links = {k: {s: neighbours(s, k, cache) for s in seeds} for k in LINKS}
            row = dict(rid=rid, tag=tag, hits=v["count"], seeds=len(seeds), positives=len(pos), missed=len(missed), uncounted=len(other))
            allc = set()
            cands = {name: {p for kind, n in parts for s in seeds for p in links[kind][s][:n]} - ids for name, parts in METHODS.items()}
            for c in cands.values(): allc |= c
            passing = within(allc, maxdate, cache) if allc else set()
            for name, c in cands.items():
                c = c & passing
                row[f"{name}_added"] = len(c); row[f"{name}_recovered"] = len(c & set(missed))
                tot[name].update(added=len(c), recovered=len(c & set(missed)), uncounted_found=len(set(other) & (ids | c)))
            tot["all"].update(hits=v["count"], missed=len(missed), uncounted=len(other), uncounted_in_search=len(set(other) & ids), seeds=len(seeds))
            per.append(row)
    base = tot.pop("all")
    methods = {n: dict(c, recovered_share=c["recovered"] / base["missed"], added_share=c["added"] / base["hits"]) for n, c in tot.items()}
    out = dict(reviews=len(per), **base, methods=methods,
               G1_pass=bool(methods["primary"]["recovered_share"] >= 0.5), G2_pass=bool(methods["primary"]["added_share"] <= 0.20), per_review=per)
    (ROOT / "outputs/ag_report.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(f"reviews {len(per)}  original hits {base['hits']}  seeds {base['seeds']}  missed includes {base['missed']}  listed-but-uncounted {base['uncounted']} (in original search {base['uncounted_in_search']})")
    for n, m in methods.items():
        print(f"{n:8s} recovered {m['recovered']:3d} ({m['recovered_share']:.2f})  records added {m['added']:6d} ({m['added_share']:.3f})  uncounted found {m['uncounted_found']}")
    print("G1", out["G1_pass"], " G2", out["G2_pass"])
    for r in sorted(per, key=lambda r: -r["missed"])[:7]:
        print(f"  {r['rid']}: hits {r['hits']} seeds {r['seeds']} missed {r['missed']} recovered {r['primary_recovered']} added {r['primary_added']}")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
