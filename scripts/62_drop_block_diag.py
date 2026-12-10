"""Exploratory (no AI, no tuning): for each saved AI-written search, drop one top-level AND-block at a time and report
recall of countable includes vs records added. Usage: python scripts/62_drop_block_diag.py <llm_runs_dir>
Writes outputs/ae_drop_block.json."""
import importlib.util, json, re, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from cardiotitan import pubmed  # noqa: E402

_KEEP = []


def _load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"scripts/{name}.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    _KEEP.append(sys.stdout)
    return m


s40 = _load("40_fresh_pools")
SETS = {"u": ("u_reviews.json", "u_search"), "u2": ("u2_reviews.json", "u2_search"), "ab4": ("ab_reviews.json", "ab_search")}


def blocks(q):
    """Split a query into top-level AND-joined parenthesised blocks; None if it does not parse cleanly."""
    q = q.strip(); out, depth, cur = [], 0, ""
    toks = re.split(r"(\(|\)|\s+AND\s+)", q)
    for t in toks:
        if t == "(": depth += 1
        elif t == ")": depth -= 1
        if depth == 0 and re.fullmatch(r"\s+AND\s+", t or ""):
            out.append(cur.strip()); cur = ""
        else:
            cur += t
    out.append(cur.strip())
    return out if depth == 0 and all(b.startswith("(") and b.endswith(")") for b in out) else None


def main(runs):
    cache = pubmed.Cache(ROOT / "data/raw" / pubmed.CACHE_FILE); rows = []
    for tag, (rev_file, qdir) in SETS.items():
        revs = {r["review_id"]: r for r in json.loads((ROOT / "data/processed" / rev_file).read_text(encoding="utf-8"))}
        Q = json.loads((Path(runs) / qdir / "queries.json").read_text(encoding="utf-8"))
        for rid, q in Q.items():
            if rid not in revs: continue
            listed = [str(p) for p in revs[rid]["pmids"]]; recs = pubmed.fetch_records(listed, cache)
            pos = [p for p in listed if p in recs and str(recs[p]["year"]).isdigit() and int(recs[p]["year"]) >= 2016
                   and set(recs[p]["ptypes"]) & s40.TRIAL and not set(recs[p]["ptypes"]) & s40.NOT_PRIMARY]
            if not pos: continue
            yrs = [int(recs[p]["year"]) for p in pos]; maxd = str(max(yrs) + 1)
            bl = blocks(q)
            def run(parts):
                for attempt in range(6):                       # NCBI sometimes answers 200 with a garbled body
                    try:
                        v = pubmed.cached_search(f"({' AND '.join(parts)}) AND ({s40.RCT_FILTER})", cache, mindate="2016/01/01", maxdate=maxd, cap=20000)
                        return set(v["ids"]), v["count"]
                    except (json.JSONDecodeError, pubmed.PubMedError):
                        time.sleep(min(2 ** attempt, 30))
                raise pubmed.PubMedError(f"search failed after 6 tries for {rid}")
            ids, n = run(bl if bl else [q])
            row = dict(rid=rid, set=tag, n_blocks=len(bl) if bl else 0, pos=len(pos), base_recall=sum(p in ids for p in pos) / len(pos), base_hits=n, drops=[])
            if bl and len(bl) > 1:
                for i in range(len(bl)):
                    try:
                        ids2, n2 = run(bl[:i] + bl[i + 1:])
                    except pubmed.PubMedError:
                        row["drops"].append(dict(block=bl[i][:70], error="search failed after 6 tries")); continue
                    row["drops"].append(dict(block=bl[i][:70], recall=sum(p in ids2 for p in pos) / len(pos), hits=n2, capped=n2 > 20000))
            rows.append(row); print(rid, tag, f"blocks={row['n_blocks']} recall={row['base_recall']:.2f} hits={n}", [(round(d['recall'], 2), d['hits']) if 'recall' in d else 'ERR' for d in row['drops']], flush=True)
    (ROOT / "outputs/ae_drop_block.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
