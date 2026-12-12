"""HF1/HF2 (docs/hf_ivabradine_pilot_preregistration.md): earlier meta-analyses as a screening-order guide and as training data for a tight search.
Reads data/raw/hf1/<module>/{studies.csv,reviews.json}; queries PubMed (counts and PMIDs only; no key, no personal details). Writes outputs/hf1_report.json.
No AI scoring. Usage: python scripts/67_hf1_analysis.py"""
import csv, json, re, statistics, sys, time
from datetime import date
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parents[1]
H = ROOT / "data/raw/hf1"
E = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
CACHE = H / "esearch_cache.json"
WRONG = {"7682045", "7869391"}                      # cited by review 34636643 but are other papers (scripts/69)
FIXED = "--corrected" in sys.argv
cache = json.loads(CACHE.read_text(encoding="utf-8")) if CACHE.exists() else {}

MODULES = {"ivabradine": "HF-09", "sglt2": "HF-07", "iron": "HF-14"}
EXTRA = {
    "ivabradine": '"Ivabradine"[Mesh] OR "ivabradine"[nm] OR ivabradine[ot]',
    "sglt2": '"Sodium-Glucose Transporter 2 Inhibitors"[Mesh] OR "Sodium-Glucose Transporter 2 Inhibitors"[Pharmacological Action] OR dapagliflozin[nm] OR empagliflozin[nm] OR canagliflozin[nm] OR ertugliflozin[nm] OR sotagliflozin[nm] OR dapagliflozin[ot] OR empagliflozin[ot] OR sotagliflozin[ot]',
    "iron": '"ferric carboxymaltose"[nm] OR "ferric derisomaltose"[nm] OR "Iron-Dextran Complex"[Mesh] OR "Ferric Oxide, Saccharated"[Mesh] OR "Anemia, Iron-Deficiency"[Mesh] OR "Iron Deficiencies"[Mesh] OR "intravenous iron"[ot] OR "iron deficiency"[ot] OR "ferric carboxymaltose"[ot]',
}
TERMS = ['"Randomized Controlled Trial"[pt]', '"Controlled Clinical Trial"[pt]', '"Clinical Trial"[pt]', 'randomized[tiab]', 'randomised[tiab]', 'randomly[tiab]', 'random*[tiab]',
         'placebo[tiab]', '"double-blind"[tiab]', '"Double-Blind Method"[mh]', 'trial[ti]', 'trial[tiab]']


def call(endpoint, data):
    for attempt in range(6):
        try:
            r = requests.post(E + endpoint, data=data, timeout=90, headers={"User-Agent": "research-screening-client"})
            if r.status_code == 200:
                j = json.loads(r.text, strict=False)
                if "esearchresult" not in j or "ERROR" not in j["esearchresult"]:
                    time.sleep(0.4); return j
        except (requests.RequestException, ValueError):
            pass
        time.sleep(2 ** attempt)
    raise RuntimeError(f"PubMed request failed: {endpoint} {str(data)[:200]}")          # fail closed


def esearch(term, lo=date(1900, 1, 1), hi=date(2026, 12, 31)):
    """All PMIDs for term within publication dates lo..hi; splits the range when PubMed's 9,999 limit is exceeded."""
    if lo > hi:
        return set()
    key = f"{term}|{lo}|{hi}"
    if key not in cache:
        t = f'({term}) AND ("{lo:%Y/%m/%d}"[pdat] : "{hi:%Y/%m/%d}"[pdat])'
        j = call("esearch.fcgi", dict(db="pubmed", term=t, retmax=9999, retmode="json"))["esearchresult"]
        n = int(j["count"])
        if n > 9999:
            if lo == hi:
                raise RuntimeError("more than 9999 records on one date")
            mid = date.fromordinal((lo.toordinal() + hi.toordinal()) // 2)
            cache[key] = sorted(esearch(term, lo, mid) | esearch(term, date.fromordinal(mid.toordinal() + 1), hi))
        else:
            assert len(j["idlist"]) == n, f"incomplete id list {len(j['idlist'])} of {n}"
            cache[key] = j["idlist"]
        CACHE.write_text(json.dumps(cache), encoding="utf-8")
    return set(cache[key])


def among(term, pmids):
    """Which of these PMIDs match term, decided by PubMed."""
    if not pmids:
        return set()
    ids = " OR ".join(f"{p}[uid]" for p in sorted(pmids))
    j = call("esearch.fcgi", dict(db="pubmed", term=f"({term}) AND ({ids})", retmax=9999, retmode="json"))["esearchresult"]
    return set(j["idlist"])


def queries(mod):
    lines = (H / "protocol_v0.2.txt").read_text(encoding="utf-8").splitlines()
    i = next(n for n, l in enumerate(lines) if l.strip().startswith(MODULES[mod] + " —") and "Draft" in l)
    i = next(n for n in range(i, len(lines)) if lines[n].strip() == "PubMed broad primary-study search")
    broad = lines[i + 1].replace("PubMed previous-review search", "").strip()
    assert broad.startswith('("Heart Failure"[Mesh]') and broad.endswith(")"), broad[-80:]
    return broad, broad[:-1] + " OR " + EXTRA[mod] + ")"


def is_rct_row(mod, x):
    if mod == "sglt2":
        return x["sglt2_study"] == "yes" and not re.match(r"(observational|meta-analysis|pooled|cross-trial)", x["report_design"])
    if mod == "ivabradine":
        return not re.search(r"(?i)not an rct|non-randomi[sz]ed", x["source_location"])
    return not re.search(r"(?i)non-randomi[sz]ed|retrospective|observational|design report|oral iron", x["study_label"])


def studies(mod):
    """Group report rows into studies: shared PMID or same normalised label."""
    rows = [x for x in csv.DictReader(open(H / mod / "studies.csv", encoding="utf-8-sig")) if is_rct_row(mod, x)]
    if FIXED:
        for x in rows:
            if x["report_pmid"].strip() in WRONG:
                x["report_pmid"] = ""
    parent = list(range(len(rows)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]; i = parent[i]
        return i
    seen = {}
    for i, x in enumerate(rows):
        lab = re.sub(r"[^a-z0-9]", "", re.sub(r"\(.*?\)|\[.*?\]", "", x["study_label"].lower()))
        for key in ([("p", x["report_pmid"].strip())] if x["report_pmid"].strip() else []) + ([("l", lab)] if lab else []):
            if key in seen:
                parent[find(i)] = find(seen[key])
            else:
                seen[key] = i
    G = {}
    for i, x in enumerate(rows):
        s = G.setdefault(find(i), dict(labels=set(), pmids=set(), hf=False, inc=set(), exc=set()))
        s["labels"].add(x["study_label"]); s["hf"] |= x["population_has_clinical_HF"] == "yes"
        if x["report_pmid"].strip().isdigit():
            s["pmids"].add(x["report_pmid"].strip())
        (s["inc"] if x["status"] == "included" else s["exc"]).add(x["review_pmid"])
    return list(G.values()), rows


def reviews(mod):
    J = json.loads((H / mod / "reviews.json").read_text(encoding="utf-8"))
    L = J if isinstance(J, list) else J["reviews"]
    return sorted((date.fromisoformat(r["search_end_date"]), str(r["pmid"])) for r in L)


def check_pmids(pmids):
    found = set()
    p = sorted(pmids)
    for i in range(0, len(p), 200):
        j = call("esummary.fcgi", dict(db="pubmed", id=",".join(p[i:i + 200]), retmode="json"))["result"]
        found |= {u for u in j.get("uids", []) if "error" not in j[u]}
    return found


def minus_12_months(d):
    return d.replace(year=d.year - 1, day=min(d.day, 28))


def main():
    out = {}
    for mod in MODULES:
        S, rows = studies(mod); R = reviews(mod); broad, mesh = queries(mod)
        allp = {p for s in S for p in s["pmids"]}; real = check_pmids(allp)
        for s in S:
            s["pmids"] &= real
        M = dict(rct_rows=len(rows), studies=len(S), pmids=len(allp), pmids_not_found=sorted(allp - real), reviews=len(R),
                 big_groups=[sorted(s["labels"]) for s in S if len(s["labels"]) > 3], targets=[])
        M["excluded_rows_with_reason"] = sum(x["status"] == "excluded" and bool(x["exclusion_reason"].strip()) for x in rows)
        M["excluded_rows_with_reason_and_pmid"] = sum(x["status"] == "excluded" and bool(x["exclusion_reason"].strip()) and x["report_pmid"].strip().isdigit() for x in rows)
        for d, pm in R:
            earlier = {p for e, p in R if e < d}
            ref = [s for s in S if s["hf"] and pm in s["inc"]]
            if not earlier or not ref:
                continue
            known = [s for s in S if s["inc"] & earlier]
            cut = minus_12_months(max(e for e, _ in R if e < d))
            qb, qm = esearch(broad, hi=d), esearch(mesh, hi=d)
            window = qm & esearch(mesh, lo=date.fromordinal(cut.toordinal() + 1), hi=d)
            tier1 = {p for s in known for p in s["pmids"]}
            withp = [(i, s) for i, s in enumerate(S) if s["hf"] and pm in s["inc"] and s["pmids"]]
            # HF2: design terms chosen on earlier reviews' reports only
            train = {p for s in known if s["hf"] for p in s["pmids"]}
            T, chosen, tight = {}, [], set()
            if train:
                T = {t: among(t, train) for t in TERMS}
                hits = {t: len(esearch(f"({mesh}) AND {t}", hi=d)) for t in TERMS}
                left = set().union(*T.values())
                while left:
                    best = max(TERMS, key=lambda t: (len(T[t] & left), -hits[t], -TERMS.index(t)))
                    chosen.append(best); left -= T[best]
                tight = esearch(f"({mesh}) AND ({' OR '.join(chosen)})", hi=d)
            new = [(i, s) for i, s in withp if not (s["inc"] & earlier)]
            M["targets"].append(dict(
                review=pm, search_end=str(d), cutoff=str(cut), earlier_reviews=len(earlier),
                q_broad=len(qb), q_mesh=len(qm), ref_studies=len(ref), ref_without_pmid=len(ref) - len(withp),
                missed_by_q_broad=[sorted(s["labels"]) for _, s in withp if not (s["pmids"] & qb)],
                gained_by_q_mesh=sum(1 for _, s in withp if s["pmids"] & qm and not s["pmids"] & qb),
                in_earlier_lists=sum(bool(s["inc"] & earlier) for _, s in withp),
                new_in_window=sum(1 for _, s in new if s["pmids"] & window),
                tier3=[sorted(s["labels"]) for _, s in new if not (s["pmids"] & window)],
                reached=sum(1 for _, s in withp if s["inc"] & earlier or s["pmids"] & window), n=len(withp),
                tier12_records=len((tier1 & qm) | window), tier12_share=len((tier1 & qm) | window) / len(qm) if qm else None,
                train_reports=len(train), train_uncovered=len(train - set().union(*T.values())) if T else None, tight_terms=chosen,
                tight_records=len(tight) if train else None, tight_share_of_broad=len(tight) / len(qb) if train and qb else None,
                test_studies=len(new), test_in_mesh=sum(1 for _, s in new if s["pmids"] & qm), test_in_tight=sum(1 for _, s in new if s["pmids"] & tight) if train else None,
                test_in_mesh_when_tight_built=sum(1 for _, s in new if s["pmids"] & qm) if train else None,
                lists_plus_tight_window=sum(1 for _, s in withp if s["inc"] & earlier or s["pmids"] & (tight & window)) if train else None,
                tight_window_records=len(tight & window) if train else None,
                missed_by_tight=[dict(labels=sorted(s["labels"]), pmids=sorted(s["pmids"])) for _, s in new if train and s["pmids"] & qm and not s["pmids"] & tight]))
            print(mod, pm, d, "done", flush=True)
        # B1 over every reference study of the module, ceiling at the latest review date
        top = R[-1][0]; qb, qm = esearch(broad, hi=top), esearch(mesh, hi=top)
        ref = [s for s in S if s["hf"] and s["inc"]]
        M["all_reference"] = dict(studies=len(ref), without_pmid=sum(not s["pmids"] for s in ref), q_broad=len(qb), q_mesh=len(qm),
                                  missed_by_q_broad=[sorted(s["labels"]) for s in ref if s["pmids"] and not s["pmids"] & qb],
                                  missed_by_q_mesh=[sorted(s["labels"]) for s in ref if s["pmids"] and not s["pmids"] & qm])
        out[mod] = M
    T = [t for M in out.values() for t in M["targets"]]
    built = [t for t in T if t["tight_records"] is not None]
    out["pooled"] = dict(targets=len(T), B2_reached=sum(t["reached"] for t in T), B2_pairs=sum(t["n"] for t in T),
                         B3_median_share=statistics.median(t["tier12_share"] for t in T),
                         T1_kept=sum(t["test_in_tight"] for t in built), T1_in_mesh=sum(t["test_in_mesh_when_tight_built"] for t in built),
                         T2_median_share=statistics.median(t["tight_share_of_broad"] for t in built),
                         lists_plus_tight_window=sum(t["lists_plus_tight_window"] for t in built), lists_pairs=sum(t["n"] for t in built),
                         median_window_share_of_broad=statistics.median(t["tight_window_records"] / t["q_broad"] for t in built))
    (ROOT / ("outputs/hf1_report_corrected.json" if FIXED else "outputs/hf1_report.json")).write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out["pooled"], indent=1))


if __name__ == "__main__":
    main()
