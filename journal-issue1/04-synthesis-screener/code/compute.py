"""Compute every result used in the screener paper from the screener project folder (read only).

Sources: <screener>/outputs/*.json, data/raw/llm_runs_scratchpad_90a43036 (stored model outputs) and
<screener>/data/processed/corpus.parquet. No network request and no model call. Nothing is written into the project.

Usage: python -X utf8 compute.py [screener_dir]   -> ../results/values.json
"""
import glob
import json
import math
import re
import statistics
import subprocess
import sys
from collections import Counter
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent
ARGS = [a for a in sys.argv[1:] if not a.startswith("-")]
SCR = Path(ARGS[0]) if ARGS else HERE.parents[3] / "cardio-titan"
RUNS = SCR / "data" / "raw" / "llm_runs_scratchpad_90a43036"


def jload(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def wil(k, n, z=1.959964):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [100 * (c - h), 100 * min(1.0, c + h)]


def cp(k, n, level=0.95):
    """Clopper-Pearson interval, in percent."""
    from scipy.stats import beta
    a = (1 - level) / 2
    lo = 0.0 if k == 0 else beta.ppf(a, k, n - k + 1)
    hi = 1.0 if k == n else beta.ppf(1 - a, k + 1, n - k)
    return [100 * float(lo), 100 * float(hi)]


# ---------------------------------------------------------------- screening runs
def load_run(name, trunc=False, by_pmid_only=False):
    d = RUNS / name
    key = pd.read_csv(d / "key_DO_NOT_READ.csv", dtype={"pmid": str})
    rc = "rid" if "rid" in key.columns else "review"
    by = {r: set(g.pmid) for r, g in key.groupby(rc)}
    rows, merged = [], {}
    for f in sorted(glob.glob(str(d / "out_*.json"))):
        i = re.search(r"out_(\d+)", f).group(1)
        if trunc and (d / f"trunc_out_{i}.json").exists():
            f = str(d / f"trunc_out_{i}.json")
        o = jload(f)
        pm = {str(r["pmid"]) for r in jload(d / f"in_{i}.json")["records"]}
        assert set(o) == pm, f
        cand = [r for r, s in by.items() if pm <= s]
        assert len(cand) >= 1, f
        for k, v in o.items():
            s = float(v[0] if isinstance(v, list) else v)
            why = str(v[1]).strip().lower() if isinstance(v, list) else ""
            rows.append(dict(batch=i, rid=cand[0], pmid=str(k), s=s, why=why))
            merged[str(k)] = s
    key = key.rename(columns={rc: "rid"})
    if by_pmid_only:
        m = key[key.pmid.isin(merged)].copy()
        m["s"] = m.pmid.map(merged)
        return m
    m = pd.DataFrame(rows).merge(key[["rid", "pmid", "label"]], on=["rid", "pmid"])
    return m


def boot(inc, t=25, draws=20000):
    g = inc.assign(k=inc.s >= t).groupby("rid").k.agg(["sum", "size"])
    rng = np.random.default_rng(0)
    idx = rng.integers(0, len(g), (draws, len(g)))
    b = g["sum"].values[idx].sum(1) / g["size"].values[idx].sum(1)
    return [float(x) for x in 100 * np.quantile(b, [0.025, 0.975])]


def summary(df, t=25):
    inc, neg = df[df.label == 1], df[df.label == 0]
    tp, tn = int((inc.s >= t).sum()), int((neg.s < t).sum())
    per = inc.assign(k=inc.s >= t).groupby("rid").k.mean()
    size = df.groupby("rid").size()
    ni = inc.groupby("rid").size()
    return dict(records=len(df), distinct=int(df.pmid.nunique()), includes=len(inc), tp=tp, fn=len(inc) - tp,
                fp=len(neg) - tn, tn=tn, neg=len(neg), recall=100 * tp / len(inc), ci=wil(tp, len(inc)),
                spec=100 * tn / len(neg), spec_ci=wil(tn, len(neg)), macro=100 * float(per.mean()),
                ge95=int((per >= 0.95).sum()), reviews=int(df.rid.nunique()),
                cochrane=int(sum(not r.startswith("PMC") for r in size.index)),
                inc_med=float(ni.median()), inc_min=int(ni.min()), inc_max=int(ni.max()),
                rec_med=float(size.median()), rec_min=int(size.min()), rec_max=int(size.max()))


def screening():
    out = {}
    corpus = pd.read_parquet(SCR / "data" / "processed" / "corpus.parquet", columns=["review_id", "pmid", "split_key"])
    full = corpus.groupby("review_id").size().to_dict()

    a = load_run("llm_sealed")

    def share(df, t):
        th = tn = 0
        for rid, g in df.groupby("rid"):
            y, s = g.label.values, g.s.values
            pos, neg = int(y.sum()), int((y == 0).sum())
            mi = int(((s < t) & (y == 1)).sum())
            sp = float((s[y == 0] < t).mean()) if neg else float("nan")
            n = full[rid]
            th += (pos - mi) + (0 if neg == 0 else (1 - sp) * max(0, n - pos)) + np.ceil(0.002 * n)
            tn += n
        return 100 * th / tn

    out["A_corr"] = summary(a)
    out["A_corr"]["share"] = share(a, 25)
    out["A_corr_30"] = summary(a, 30)
    out["clusters_sealed"] = int(corpus[corpus.review_id.isin(a.rid)].split_key.nunique())

    reg = jload(SCR / "outputs" / "sealed_llm_report.json")
    out["A_reg"] = reg["faithful_primary"]["thr25"]
    out["A_reg30"] = reg["faithful_primary"]["thr30"]
    out["A_reg_trunc"] = reg["truncated_disclosed"]["thr25"]
    breg = jload(SCR / "outputs" / "sealed_realistic_report.json")
    out["B_reg"] = {k: v for k, v in breg.items() if k != "per_review"}

    for name, trunc in (("A_batches_first", True), ("A_batches_second", False)):
        t = load_run("llm_sealed", trunc=trunc)
        same = [g.groupby(["s", "why"]).size().max() / len(g) > 0.6 for _, g in t.groupby("batch")]
        out[name] = [int(sum(same)), len(same)]

    t = load_run("fresh_A")
    miss = t[(t["label"] == 1) & (t["s"] < 25)].groupby("rid").size().sort_values(ascending=False)
    out["C_top_miss"] = [str(miss.index[0]), int(miss.iloc[0])]

    b = load_run("pool_sealed")
    out["B_corr"] = summary(b)
    sb = out["B_corr"]
    rec = sb["recall"] / 100
    sp = sb["spec"] / 100
    spread = []
    for _, g in b.groupby("rid"):
        r = 1 - ((g.s < 25) & (g.label == 1)).sum() / g.label.sum()
        s = (g[g.label == 0].s < 25).mean()
        spread.append(1000 * (0.02 * r + 0.98 * (1 - s) + 0.002))
    sb["reads"] = 1000 * (0.02 * rec + 0.98 * (1 - sp) + 0.002)
    sb["reads_med"], sb["reads_max"] = float(np.median(spread)), float(max(spread))
    b["bulk"] = False
    nb = 0
    for _, g in b.groupby("batch"):
        (sv, wv), c = Counter(zip(g.s, g.why)).most_common(1)[0]
        if c / len(g) >= 0.6:
            nb += 1
            b.loc[g[(g.s == sv) & (g.why == wv)].index, "bulk"] = True
    nn = b[(~b.bulk) & (b.label == 0)]
    spn = float((nn.s < 25).mean())
    out["bulk"] = dict(batches=nb, of=int(b.batch.nunique()), records=int(b.bulk.sum()),
                       includes=int((b.bulk & (b.label == 1)).sum()), others=len(nn), spec=100 * spn,
                       reads=1000 * (0.02 * rec + 0.98 * (1 - spn) + 0.002))

    runs = {"B": b, "C": load_run("fresh_A"), "C3": load_run("fresh_B"), "D": load_run("pmc_strict"),
            "E": load_run("real_search")}
    for k in ("C", "C3", "D", "E"):
        out[k] = summary(runs[k])
    for k in ("C", "C3", "D"):
        s = out[k]
        s["reads"] = 1000 * (0.02 * s["recall"] / 100 + 0.98 * (1 - s["spec"] / 100) + 0.002)
    fr = jload(SCR / "outputs" / "fresh_ab_report.json")["systems"]
    out["C_union"] = {k: v for k, v in fr["A_or_B"].items() if k != "per_review"}
    out["C_reg_check"] = [fr["A"]["missed"], fr["B"]["missed"]]
    d = jload(SCR / "outputs" / "pmc_strict_report.json")
    out["D_reg_missed"] = d["missed"]
    out["D_pooled"] = d["pooled"]
    out["D_pooled"]["ci"] = wil(d["pooled"]["includes"] - d["pooled"]["missed"], d["pooled"]["includes"])
    missed_d = runs["D"][(runs["D"].label == 1) & (runs["D"].s < 25)].pmid
    out["D_missed_pmids"] = sorted(missed_d)
    e = jload(SCR / "outputs" / "real_search_report.json")
    out["E_reg_missed"] = e["missed"]
    out["E_time"] = dict(minutes=sorted(r["minutes_20s"] for r in e["per_review"]),
                         hits=sorted(r["hits"] for r in e["per_review"]), median=e["median_minutes_20s"],
                         within20=e["reviews_within_1h_at_20s"], within30=e["reviews_within_1h_at_30s"],
                         per=[[r["review_id"], r["hits"], r["minutes_20s"]] for r in e["per_review"]])
    inc_e = runs["E"]
    out["E"]["reads"] = 1000 * (0.02 * out["E"]["recall"] / 100 + 0.98 * (1 - out["E"]["spec"] / 100) + 0.002)
    c = runs["C"]
    cp_pmc = c[(c.label == 1) & c.rid.str.startswith("PMC")]
    cp_coc = c[(c.label == 1) & ~c.rid.str.startswith("PMC")]
    out["C_by_source"] = dict(pmc=[int((cp_pmc.s >= 25).sum()), len(cp_pmc)],
                              cochrane=[int((cp_coc.s >= 25).sum()), len(cp_coc)])

    allb = pd.concat([runs[k] for k in "BCDE"])
    inc = allb[allb.label == 1]
    tp = int((inc.s >= 25).sum())
    out["pool_all"] = dict(tp=tp, n=len(inc), pct=100 * tp / len(inc), ci=wil(tp, len(inc)), boot=boot(inc),
                           reviews=int(allb.rid.nunique()))
    pm = inc[inc.rid.str.startswith("PMC")]
    tp2 = int((pm.s >= 25).sum())
    out["pool_pmc"] = dict(tp=tp2, n=len(pm), pct=100 * tp2 / len(pm), ci=wil(tp2, len(pm)), boot=boot(pm),
                           reviews=int(allb[allb.rid.str.startswith("PMC")].rid.nunique()))
    g = inc.assign(miss=inc.s < 25).groupby("pmid").miss.agg(["any", "all", "size"])
    out["pool_distinct"] = dict(tp=int(len(g) - g["any"].sum()), n=len(g),
                                pct=100 * (1 - g["any"].sum() / len(g)), ci=wil(int(len(g) - g["any"].sum()), len(g)),
                                shared_rows=int((g["size"] > 1).sum()), miss_any=int(g["any"].sum()),
                                miss_all=int(g["all"].sum()))
    # run B as registered inside the same pool
    out["pool_all_regB"] = dict(tp=tp - sb["tp"] + (breg["includes"] - breg["includes_missed"]), n=len(inc))
    out["pool_all_regB"]["pct"] = 100 * out["pool_all_regB"]["tp"] / len(inc)
    out["pool_all_regB"]["ci"] = wil(out["pool_all_regB"]["tp"], len(inc))

    # development cut-off check: PMID-only against review+PMID matching
    dev = []
    for name in ("llm_dev", "llm_dev_v2", "pool_dev"):
        new, old = load_run(name), load_run(name, by_pmid_only=True)
        diffs, sdiff = 0, 0.0
        for t in (15, 20, 25, 30, 35, 40):
            m1 = int(((new.s < t) & (new.label == 1)).sum())
            m0 = int(((old.s < t) & (old.label == 1)).sum())
            diffs += abs(m1 - m0)
            sdiff = max(sdiff, abs((new[new.label == 0].s < t).mean() - (old[old.label == 0].s < t).mean()))
        key = new.groupby("pmid").rid.nunique()
        dev.append(dict(name=name, records=len(new), includes=int(new.label.sum()), reviews=int(new.rid.nunique()),
                        diffs=diffs, spec_diff=float(sdiff), shared=int((key > 1).sum())))
    out["dev"] = dev

    # appendix per-review counts
    ao = jload(SCR / "outputs" / "sealed_llm_report.json")["faithful_primary"]["thr25"]["reviews"]
    bo = {r["review_id"]: r for r in breg["per_review"]}
    rows = []
    for r in ao:
        rid = r["review_id"]
        q = bo[rid]
        nb_ = q["n"] - q["n_pos"]
        ga, gb = a[a.rid == rid], b[b.rid == rid]

        def pair(g):
            return (f"{int(((g.s >= 25) & (g.label == 1)).sum())}/{int((g.label == 1).sum())}",
                    f"{int(((g.s < 25) & (g.label == 0)).sum())}/{int((g.label == 0).sum())}")
        ca, cb = pair(ga), pair(gb)
        rows.append([rid, f"{r['n_pos'] - r['missed']}/{r['n_pos']}",
                     f"{round(r['spec'] * r['n_neg_sampled'])}/{r['n_neg_sampled']}", ca[0], ca[1],
                     f"{q['n_pos'] - q['missed']}/{q['n_pos']}", f"{round(q['spec'] * nb_)}/{nb_}", cb[0], cb[1]])
    out["per_review"] = rows

    s = jload(SCR / "outputs" / "sealed_report.json")
    out["lexical"] = dict(excluded=sum(x["n_auto_exclude"] for x in s["reviews"]),
                          records=sum(x["n_records"] for x in s["reviews"]),
                          missed=sum(x["n_missed"] for x in s["reviews"]),
                          includes=sum(x["n_included"] for x in s["reviews"]))
    for name, f in (("AI", "ai_heart_report"), ("AK", "ak_heart_report"), ("AIAK", "ak_pooled_heart_report")):
        h = jload(SCR / "outputs" / f"{f}.json")
        out[name] = {k: h[k] for k in ("records", "included", "excluded_after_full_text", "other_cited")}
    for name, f in (("U", "u_report"), ("W", "w_report"), ("X", "x_report"), ("Y", "y_report")):
        h = jload(SCR / "outputs" / f"{f}.json")
        out[name] = {k: v for k, v in h.items() if k not in ("per_review", "lost_records")}
    h = jload(SCR / "outputs" / "aa_report.json")
    out["aa_file"] = dict(records=h["records"], includes=h["includes"], hits=h["hits"], recall75=100 * h["K75"]["recall"])
    h = jload(SCR / "outputs" / "ac_ab4.json")
    out["ab"] = dict(recall=100 * h["S_75"]["recall"], share=100 * h["S_75"]["share"])
    out["ad"] = jload(SCR / "outputs" / "ad_report.json")["summary"]
    al = jload(SCR / "outputs" / "al_report.json")
    out["al"] = {k: v for k, v in al.items() if k != "lost"}

    out["wilson_n_for_99"] = next(n for n in range(1, 5000) if wil(n, n)[0] >= 99)
    out["AI"]["reviews"] = jload(SCR / "outputs" / "ai_heart_report.json")["reviews"]
    after_review(out, runs)
    after_panel(out, runs)
    return out


# ---------------------------------------------------------------- additions after the independent review (12 December 2026)
DEV_REVIEW = "PMC13186259"  # run E review that was also a development review
RUN_DIRS = dict(dev=("llm_dev", "llm_dev_v2", "pool_dev"), A=("llm_sealed",), B=("pool_sealed",),
                C=("fresh_A", "fresh_B"), D=("pmc_strict",), E=("real_search",))
TRIAL = {"Randomized Controlled Trial", "Controlled Clinical Trial", "Clinical Trial", "Pragmatic Clinical Trial",
         "Equivalence Trial"}  # scripts/26 and 29
NOT_PRIMARY = {"Meta-Analysis", "Systematic Review", "Review", "Editorial", "Comment", "Letter", "News",
               "Published Erratum", "Retraction of Publication", "Retracted Publication", "Practice Guideline",
               "Guideline", "Case Reports"}


def review_ids(name):
    k = pd.read_csv(RUNS / name / "key_DO_NOT_READ.csv", dtype=str)
    return set(k["rid" if "rid" in k.columns else "review"])


def reuse():
    used = {run: set().union(*(review_ids(n) for n in names)) for run, names in RUN_DIRS.items()}
    e = used["E"]
    earlier = {r: [run for run in ("dev", "A", "B", "C", "D") if r in used[run]] for r in sorted(e)}
    return dict(earlier=earlier, reused=sorted(r for r in e if earlier[r]), unused=sorted(r for r in e if not earlier[r]),
                held_back_before_A=len(used["A"] & used["dev"]), c_before=len(used["C"] & (used["dev"] | used["A"])),
                d_before=len(used["D"] & (used["dev"] | used["A"] | used["C"])))


def dropped():
    """Table-cited PMIDs of runs D and E that were not counted as included studies, by reason (cache read only)."""
    import sqlite3
    sys.path.insert(0, str(SCR / "src"))
    from cardiotitan import pubmed
    from cardiotitan.pmc import extract_strict
    db = sqlite3.connect((SCR / "data" / "raw" / pubmed.CACHE_FILE).resolve().as_uri() + "?mode=ro", uri=True)
    out = {}
    for run, name in (("D", "pmc_strict"), ("E", "real_search")):
        k = pd.read_csv(RUNS / name / "key_DO_NOT_READ.csv", dtype=str)
        t = dict(reviews=0, cited=0, counted=0, non_trial_type=0, no_trial_tag=0, other=0)
        for rid, g in k.groupby("rid"):
            cited = set(extract_strict((SCR / "data" / "raw" / "pmc" / f"{rid}.xml").read_text(encoding="utf-8"))["pmids"])
            pos = set(g[g.label == "1"].pmid)
            assert pos <= cited, rid
            t["reviews"] += 1
            t["cited"] += len(cited)
            t["counted"] += len(pos)
            for p in cited - pos:
                row = db.execute("select js from rec where pmid=?", (p,)).fetchone()
                types = set(json.loads(row[0])["ptypes"]) if row else None
                if types is not None and types & NOT_PRIMARY:
                    t["non_trial_type"] += 1
                elif types is not None and not types & TRIAL:
                    t["no_trial_tag"] += 1
                else:
                    t["other"] += 1
        assert t["cited"] == t["counted"] + t["non_trial_type"] + t["no_trial_tag"] + t["other"], run
        out[run] = t
    db.close()
    return out


def pool(df):
    inc = df[df.label == 1]
    tp = int((inc.s >= 25).sum())
    return dict(tp=tp, n=len(inc), pct=100 * tp / len(inc), ci=wil(tp, len(inc)), boot=boot(inc),
                reviews=int(df.rid.nunique()))


def after_review(out, runs):
    out["reuse"] = reuse()
    out["dropped"] = dropped()
    e = runs["E"]
    for key, sub in (("E_nodev", e[e.rid != DEV_REVIEW]), ("E_unused", e[e.rid.isin(out["reuse"]["unused"])])):
        out[key] = summary(sub)
    rep = jload(SCR / "outputs" / "real_search_report.json")["per_review"]
    mins = {r["review_id"]: r["minutes_20s"] for r in rep}
    out["E_unused_minutes"] = sorted(mins[r] for r in out["reuse"]["unused"])
    allb = pd.concat([runs[k] for k in "BCDE"])
    nd = allb[allb.rid != DEV_REVIEW]
    out["pool_nodev"] = pool(nd)
    out["pool_nodev_pmc"] = pool(nd[nd.rid.str.startswith("PMC")])
    inc = nd[nd.label == 1]
    g = inc.assign(miss=inc.s < 25).groupby("pmid").miss.agg(["any", "all", "size"])
    k = int(len(g) - g["any"].sum())
    out["pool_nodev_distinct"] = dict(tp=k, n=len(g), pct=100 * k / len(g), ci=wil(k, len(g)),
                                      shared_rows=int((g["size"] > 1).sum()), miss_any=int(g["any"].sum()),
                                      miss_all=int(g["all"].sum()))
    # clustering-adjusted interval for the distinct-record estimate: resample whole reviews, then count each
    # distinct record once among the resampled reviews (kept = not missed in any review in which it appears)
    rids = sorted(inc.rid.unique())
    pids = sorted(inc.pmid.unique())
    ri, pi_ = {r: i for i, r in enumerate(rids)}, {p: i for i, p in enumerate(pids)}
    M = np.zeros((len(rids), len(pids)))
    Mis = np.zeros((len(rids), len(pids)))
    for r_, p_, s_ in zip(inc.rid, inc.pmid, inc.s):
        M[ri[r_], pi_[p_]] = 1
        Mis[ri[r_], pi_[p_]] = 1 if s_ < 25 else 0
    rng = np.random.default_rng(0)
    shares = []
    for _ in range(5000):
        mult = np.bincount(rng.integers(0, len(rids), len(rids)), minlength=len(rids))
        present = (mult @ M) > 0
        missed = (mult @ Mis) > 0
        shares.append(100 * (present & ~missed).sum() / present.sum())
    out["pool_nodev_distinct"]["boot"] = [float(x) for x in np.quantile(shares, [0.025, 0.975])]
    out["pool_nodev_distinct"]["boot_reviews"] = len(rids)
    reg_b = jload(SCR / "outputs" / "sealed_realistic_report.json")
    tp = out["pool_nodev"]["tp"] - out["B_corr"]["tp"] + (reg_b["includes"] - reg_b["includes_missed"])
    n = out["pool_nodev"]["n"]
    out["pool_nodev_regB"] = dict(tp=tp, n=n, pct=100 * tp / n, ci=wil(tp, n))


# ---------------------------------------------------------------- additions after the panel review (12 December 2026)
# Later tests on reviews not used before (sets 1 to 3 = project runs U, AA, AB) and the publication-type filter.
SETS = (("1", "u", "u", "u"), ("2", "u2", "u2", "u2"), ("3", "ab4", "ab4", "ab"))  # label, pool tag, run tag, survey tag
FAULTY = (("u", 17), ("u", 18), ("u", 19))  # batches judged after the results to be scored wrongly (no score above 8)


def later_batches(P, tag):
    """(batch number, review, chunk) in the order of scripts/41, 48 and 49: per review, shuffled, cut into 40s."""
    k = 0
    for rid, g in P.groupby("review_id"):
        g = g.sample(frac=1, random_state=0)
        for c0 in range(0, len(g), 40):
            yield k, rid, g.iloc[c0:c0 + 40]
            k += 1


def later_scores():
    rows, truncated = [], []
    for label, pool_tag, run_tag, _ in SETS:
        P = pd.read_parquet(SCR / "data" / "processed" / f"pools_{pool_tag}.parquet")
        for k, rid, ch in later_batches(P, pool_tag):
            inp = [json.loads(x)["pmid"] for x in
                   (RUNS / f"{run_tag}_A" / f"in_{k:02d}.jsonl").read_text(encoding="utf-8").splitlines()[1:]]
            assert inp == [str(x) for x in ch.pmid], (label, k)
            a = jload(RUNS / f"{run_tag}_A" / f"out_{k:02d}.json")
            b = jload(RUNS / f"{run_tag}_B" / f"out_{k:02d}.json")
            assert set(a) == set(inp) == set(b), (label, k)
            tf = RUNS / f"{run_tag}_B" / f"out_{k:02d}_truncated_read.json"
            t = jload(tf) if tf.exists() else None
            if t:
                truncated.append((label, k))
            for x in ch.itertuples():
                q = str(x.pmid)
                rows.append(dict(set=label, tag=run_tag, batch=k, rid=rid, pmid=q, label=int(x.label),
                                 s=float(a[q][0]), b=float(b[q][0]), bt=float((t or b)[q][0])))
    return pd.DataFrame(rows), truncated


def later_counts(d):
    inc, neg = d[d.label == 1], d[d.label == 0]
    k1 = int((inc.s >= 25).sum())
    both = int(((inc.s >= 25) | (inc.b >= 25)).sum())
    n = len(inc)
    return dict(reviews=int(d.rid.nunique()), records=len(d), includes=n, kept=k1, recall=100 * k1 / n, ci=wil(k1, n),
                boot=boot(inc), others=len(neg), tn=int((neg.s < 25).sum()), spec=100 * float((neg.s < 25).mean()),
                both=both, both_recall=100 * both / n, both_ci=wil(both, n),
                both_spec=100 * float(((neg.s < 25) & (neg.b < 25)).mean()),
                second=int((inc.b >= 25).sum()))


def later():
    d, truncated = later_scores()
    out = {label: later_counts(d[d.set == label]) for label, *_ in SETS}
    out["all"] = later_counts(d)
    bad = pd.Series([(t, b) in FAULTY for t, b in zip(d.tag, d.batch)], index=d.index)
    out["faulty"] = dict(batches=len(FAULTY), records=int(bad.sum()), includes=int(d[bad].label.sum()),
                         kept=int(((d[bad].label == 1) & (d[bad].s >= 25)).sum()),
                         second=int(((d[bad].label == 1) & (d[bad].b >= 25)).sum()),
                         max_score=int(d[bad].s.max()), reviews=int(d[bad].rid.nunique()))
    out["without_faulty"] = later_counts(d[~bad])
    low = d.groupby(["tag", "batch"]).agg(m=("s", "max"), inc=("label", "sum"))
    out["low_batches_with_includes"] = [[t, int(b), float(r.m), int(r.inc)] for (t, b), r in
                                        low[(low.m <= 12) & (low.inc > 0)].iterrows()]
    s3 = d[d.set == "3"].assign(b=d[d.set == "3"].bt)
    out["set3_truncated"] = dict(batches=len(truncated), **later_counts(s3))
    # search recall, sample sizes and the publication-type filter
    for label, pool_tag, _, survey in SETS:
        sv = pd.read_csv(SCR / "outputs" / f"{survey}_search_survey.csv")
        g = d[d.set == label]
        sv = sv[sv.review_id.isin(g.rid)]
        out[label].update(eligible=int(sv.n_pos.sum()), retrieved=int(sv.n_retrieved.sum()),
                          sampled=int(sv.n_sampled.sum()))
        out[label]["removed"] = 100 * (1 - out[label]["others"] / out[label]["sampled"])
    out["all"].update({k: sum(out[x][k] for x in "123") for k in ("eligible", "retrieved", "sampled")})
    out["all"]["removed"] = 100 * (1 - out["all"]["others"] / out["all"]["sampled"])
    # no later review had been scored before
    earlier = set().union(*(review_ids(n) for names in RUN_DIRS.values() for n in names))
    for f in ("pools_topics", "pools_dev", "pools_sealed", "pools_fresh", "pools_pmcstrict", "pools_real"):
        earlier |= set(pd.read_parquet(SCR / "data" / "processed" / f"{f}.parquet", columns=["review_id"]).review_id)
    out["used_before"] = len(set(d.rid) & earlier)
    out["between_sets"] = int((d.groupby("rid").set.nunique() > 1).sum())
    out["mined_set3"] = int(pd.read_parquet(SCR / "data" / "processed" / "pools_ab.parquet", columns=["review_id"]).review_id.nunique())
    return out


def filtered(runs, pools):
    """Share of the sampled other hits removed by the publication-type filter (or not retrieved) in runs B to E."""
    out = {}
    for run, (tag, cap) in pools.items():
        df = runs[run]
        per = []
        for rid, g in df.groupby("rid"):
            drawn = cap - int((g.label == 1).sum())
            kept = int((g.label == 0).sum())
            assert kept <= drawn, (run, rid)
            per.append((rid, drawn, kept))
        d, k = sum(x[1] for x in per), sum(x[2] for x in per)
        sh = [100 * (1 - x[2] / x[1]) for x in per]
        out[run] = dict(drawn=d, kept=k, removed=100 * (1 - k / d), lo=min(sh), hi=max(sh),
                        per={x[0]: 1 - x[2] / x[1] for x in per})
    return out


def e_bounds(runs, share):
    """Run E reading time if the filter were applied to the whole search first, or every removed record were read."""
    rep = jload(SCR / "outputs" / "real_search_report.json")["per_review"]
    sv = pd.read_csv(SCR / "outputs" / "real_search_survey.csv").set_index("review_id")
    out = dict(first=[], read=[], same=[])
    for r in rep:
        rid = r["review_id"]
        g = runs["E"][runs["E"].rid == rid]
        hits = r["hits"]
        npos = int(round(float(sv.loc[rid, "search_recall"]) * float(sv.loc[rid, "n_pos"])))
        rec, sp, f = r["recall"], r["spec"], share[rid]
        rest = max(0, hits - npos)
        assert len(g)
        out["same"].append((rec * npos + (1 - sp) * rest + 0.002 * hits) / 3)
        out["first"].append((rec * npos + (1 - sp) * rest * (1 - f) + 0.002 * hits * (1 - f)) / 3)
        out["read"].append((rec * npos + rest * (f + (1 - f) * (1 - sp)) + 0.002 * hits) / 3)
    assert max(abs(a - r["minutes_20s"]) for a, r in zip(out["same"], rep)) < 1e-6
    return {k: dict(median=float(np.median(v)), within=int(sum(x <= 60 for x in v)), of=len(v))
            for k, v in out.items() if k != "same"}


def after_panel(out, runs):
    out["later"] = later()
    f = filtered(runs, dict(B=("pool_sealed", 150), C=("fresh_A", 150), D=("pmc_strict", 150), E=("real_search", 200)))
    out["E_bounds"] = e_bounds(runs, f["E"]["per"])
    out["filtered"] = {k: {a: b for a, b in v.items() if a != "per"} for k, v in f.items()}


def build():
    v = dict(screen=screening())
    v["heads"] = dict(screener=subprocess.run(["git", "-C", str(SCR), "rev-parse", "--short=7", "HEAD"],
                                              capture_output=True, text=True).stdout.strip())
    return json.loads(json.dumps(v, default=lambda o: o.item() if hasattr(o, "item") else str(o)))


if __name__ == "__main__":
    (PAPER / "results").mkdir(exist_ok=True)
    (PAPER / "results" / "values.json").write_text(json.dumps(build(), indent=1), encoding="utf-8")
    print("wrote results/values.json")
