"""Pre-registration AF: publication-type exclusion (L1) and one read per registered trial (L2).
Usage: python scripts/55_cheap_levers.py <llm_runs_dir>   Writes outputs/af_report.json. Needs data/raw/clef_tar."""
import collections, glob, importlib.util, json, sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from cardiotitan import pubmed  # noqa: E402
from cardiotitan.structured import record_flags  # noqa: E402

_spec = importlib.util.spec_from_file_location("s51", ROOT / "scripts/51_active_learning_sim.py")
s51 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(s51)   # reuses its loader (and its utf-8 stdout)
THR, CLEF = 25, ROOT / "data/raw/clef_tar"


def pools(runs):
    cache = pubmed.Cache(ROOT / "data/raw" / pubmed.CACHE_FILE)
    tot = collections.Counter(); share = collections.Counter(); per = []
    for tag in ("u", "u2", "ab4"):
        d, sv = s51.load(runs, tag)
        P = pd.read_parquet(ROOT / f"data/processed/pools_{tag}.parquet")
        for rid, g in d.groupby("rid"):
            src = P[P.review_id == rid].sample(frac=1, random_state=0)           # same order as the loader
            assert list(src.label.astype(int)) == list(g.label), f"order mismatch {rid}"
            g = g.assign(pmid=src.pmid.astype(str).to_list(),
                         nontrial=[record_flags(t, json.loads(p))["non_trial_type"] for t, p in zip(src.title, src.ptypes)])
            kept = (g.A >= THR) | (g.B >= THR)
            kept1 = kept & ~g.nontrial
            s = sv.loc[rid]; H = int(s.hits); neg_pop = max(0, H - int(s.n_retrieved)); neg = g.label == 0
            for name, k in (("base", kept), ("L1", kept1)):
                share[name] += int(k[~neg].sum()) + float(k[neg].mean()) * neg_pop
                tot[f"lost_{name}"] += int((~k[~neg]).sum())
            share["H"] += H; tot["includes"] += int((~neg).sum())
            recs = pubmed.fetch_records(g.pmid[kept].to_list(), cache)
            ncts = [recs.get(p, {}).get("nct", []) for p in g.pmid[kept]]
            keys = [n[0] if len(n) == 1 else f"rec{i}" for i, n in enumerate(ncts)]
            tot["kept_records"] += int(kept.sum()); tot["kept_reads"] += len(set(keys))
            tot["kept_linked"] += sum(len(n) == 1 for n in ncts); tot["not_fetched"] += sum(p not in recs for p in g.pmid[kept])
            per.append(dict(rid=rid, kept=int(kept.sum()), reads_L2=len(set(keys)), removed_L1=int((kept & g.nontrial).sum()),
                            includes_lost_by_L1=int((kept & g.nontrial & ~neg).sum())))
    out = dict(includes=tot["includes"], lost_both_low=tot["lost_base"], lost_with_L1=tot["lost_L1"],
               share_both_low=share["base"] / share["H"], share_with_L1=share["L1"] / share["H"],
               kept_records=tot["kept_records"], reads_after_L2=tot["kept_reads"], L2_ratio=tot["kept_reads"] / tot["kept_records"],
               kept_with_one_nct=tot["kept_linked"], not_fetched=tot["not_fetched"], per_review=per)
    out["A_pass"] = bool(out["lost_with_L1"] <= 5)
    out["B_pass"] = bool(out["share_with_L1"] <= 0.9 * out["share_both_low"])
    out["D_pass"] = bool(out["L2_ratio"] <= 0.85)
    return out


def qrels(level):
    d = collections.defaultdict(dict)
    files = glob.glob(str(CLEF / f"*{level}*.qrels"))
    assert len(files) == 2, f"expected 2 {level} qrels files, found {len(files)}"
    for f in files:
        for line in Path(f).read_text(encoding="utf-8").split("\n"):
            p = line.split()
            if len(p) == 4:
                d[p[0]][p[2]] = max(int(p[3]), d[p[0]].get(p[2], 0))
    return d


def clef():
    A, C = qrels(".abs."), qrels(".content.")
    every = sorted({p for r in A.values() for p in r})
    cache = pubmed.Cache(ROOT / "data/raw/clef_pubmed.sqlite")
    recs = pubmed.fetch_records(every, cache)
    drop = {p for p, r in recs.items() if record_flags(r["title"], r["ptypes"])["non_trial_type"]}
    tot = collections.Counter(); per = []
    for cd, judged in sorted(A.items()):
        got = [p for p in judged if p in recs]
        passed = [p for p in got if judged[p] > 0]; rejected = [p for p in got if judged[p] == 0]
        final = [p for p, v in C.get(cd, {}).items() if v > 0 and p in recs]
        row = dict(cd=cd, records=len(judged), missing=len(judged) - len(got), passed=len(passed), passed_dropped=sum(p in drop for p in passed),
                   final=len(final), final_dropped=sum(p in drop for p in final), rejected=len(rejected), rejected_removed=sum(p in drop for p in rejected))
        per.append(row); tot.update({k: v for k, v in row.items() if k != "cd"})
    out = dict(reviews=len(per), **tot, final_drop_rate=tot["final_dropped"] / tot["final"], passed_drop_rate=tot["passed_dropped"] / tot["passed"],
               rejected_removed_rate=tot["rejected_removed"] / tot["rejected"], per_review=per)
    out["C_pass"] = bool(out["final_drop_rate"] <= 0.01)
    return out


if __name__ == "__main__":
    report = dict(pools=pools(Path(sys.argv[1]).resolve()), clef=clef())
    (ROOT / "outputs/af_report.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
    for name, r in report.items():
        print(name, json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items() if k != "per_review"}))
    worst = sorted(report["clef"]["per_review"], key=lambda r: -r["final_dropped"])[:6]
    for r in worst: print(r)
