"""Recompute, after the 12 December 2026 run-score fix, the threshold tables in docs/COMPARISON.md that use runs A or B. No AI calls.
"old" repeats the faulty PMID-only match, to check that each published figure is reproduced; "new" matches on (review, PMID). Post hoc.
Usage: python scripts/74_recompute_threshold_tables.py <scratchpad_dir>   -> outputs/threshold_tables_corrected.json"""
import glob, json, re, sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from cardiotitan.runscores import load_run_scores  # noqa: E402

A_THR, P_THR = (25, 40, 50, 70, 90), (10, 15, 20, 25, 30, 35)
RUNS = dict(B="pool_sealed", C="fresh_A", D="pmc_strict", E="real_search")


def load(base, run, old=False):
    d = Path(base) / run
    key = pd.read_csv(d / "key_DO_NOT_READ.csv", dtype={"pmid": str})
    if old:                                                    # as scripts 17 and 23 did before the fix: later batches overwrite
        sc = {}
        for f in sorted(glob.glob(str(d / "out_*.json"))):
            sc.update({str(k): float(v[0]) for k, v in json.load(open(f, encoding="utf-8")).items()})
        m = key.assign(s=key.pmid.map(sc))
    else:
        m = key.merge(load_run_scores(d, key), on=["rid", "pmid"], how="left")
    assert m.s.notna().all() and len(m) == len(key), f"{run}: unscored records"
    return m


def run_a(m):
    y, s, out = m.label.values, m.s.values, []
    for t in A_THR:
        rec, spec = 1 - ((s < t) & (y == 1)).sum() / (y == 1).sum(), (s[y == 0] < t).mean()
        share = 0.02 * rec + 0.98 * (1 - spec) + 0.002
        out.append(dict(thr=t, recall=float(rec), specificity=float(spec), share=float(share), fits_1h=[round(3600 / sec / share) for sec in (20, 30, 60)]))
    return out


def pooled(parts, pmc_only):
    m = pd.concat(parts, ignore_index=True)
    inc = m[m.label == 1]
    if pmc_only:
        inc = inc[inc.rid.str.startswith("PMC")]
    return [dict(thr=t, includes=len(inc), missed=int((inc.s < t).sum()), recall=float(1 - (inc.s < t).mean())) for t in P_THR]


def main(base):
    out = {}
    for name, old in (("old", True), ("new", False)):
        P = {k: load(base, d, old and k == "B") for k, d in RUNS.items()}   # C, D and E were always matched on (review, PMID)
        out[name] = dict(run_A=run_a(load(base, "llm_sealed", old)), pooled_BCDE_pmc=pooled(P.values(), True),
                         pooled_BCD_pmc=pooled([P[k] for k in "BCD"], True), pooled_BCD_all=pooled([P[k] for k in "BCD"], False))
    for table, rows in out["new"].items():
        print(f"\n== {table}")
        for o, n in zip(out["old"][table], rows):
            print(" old", o, "\n new", n)
    (ROOT / "outputs/threshold_tables_corrected.json").write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
