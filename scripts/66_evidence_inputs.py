"""Pre-registration AL: build reviewer-D inputs for fresh pools u2 + ab4 and report coverage BEFORE any D score exists.
Rule U = excluded when A < 25 AND B < 25. Kept records with extra evidence (registry card from a stated NCT that passes the date rule,
and/or OA full-text Methods) go to reviewer D. Writes data/raw/evid2_run/in_NN.jsonl (blind: no labels, no A/B scores),
data/raw/evid2_key/band.csv (id,label,flag_nonma) and outputs/al_coverage.json.
Usage: python scripts/66_evidence_inputs.py <llm_runs_dir>   (needs data/raw/ev2 from scripts/43)"""
import importlib.util, json, re, sys, time
from pathlib import Path
import pandas as pd, requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from cardiotitan import registry_link as rl  # noqa: E402

EV, RUN, KEY = ROOT / "data/raw/ev2", ROOT / "data/raw/evid2_run", ROOT / "data/raw/evid2_key"
POOLS, PER_FILE = ["u2", "ab4"], 10
NONMA = re.compile(r"healthy\s+(volunteer|subject|participant|adult|men|male|women)", re.I)
NONMA2 = re.compile(r"pharmacokinetic|bioavailab|bioequivalen|phase\s+(1|I)\b", re.I)


def nonma(title, abstract):
    t, a = title or "", abstract or ""
    text = f"{t} {a}"
    return bool((NONMA.search(text) and NONMA2.search(text)) or re.search(r"bioequivalence", t, re.I))


def start_years(ncts):
    """Trial start year per NCT: local cardiology file, then the CT.gov API cache; missing ones are fetched (polite, cached)."""
    out = {}
    for l in open(ROOT / "data/raw/ctgov_cardio.jsonl", encoding="utf-8"):
        r = json.loads(l)
        if r["nct_id"] in ncts:
            sd = (r.get("start") or "")[:4]; out[r["nct_id"]] = int(sd) if sd.isdigit() else None
    cache = ROOT / "data/raw/ctgov_api_cache.jsonl"
    if cache.exists():
        for l in cache.read_text(encoding="utf-8").splitlines():
            r = json.loads(l)
            if r["nct"] in ncts and r["nct"] not in out and r["payload"]:
                sd = (r["payload"]["protocolSection"].get("statusModule", {}).get("startDateStruct", {}).get("date") or "")[:4]; out[r["nct"]] = int(sd) if sd.isdigit() else None
    for n in sorted(ncts - set(out)):
        for attempt in range(5):
            try:
                resp = requests.get(f"https://clinicaltrials.gov/api/v2/studies/{n}", params={"format": "json", "fields": "NCTId,StartDate"}, timeout=30, headers={"User-Agent": "research-screening-client"})
                if resp.status_code == 200:
                    sd = (resp.json().get("protocolSection", {}).get("statusModule", {}).get("startDateStruct", {}).get("date") or "")[:4]; out[n] = int(sd) if sd.isdigit() else None; break
                if resp.status_code == 404:
                    out[n] = None; break
            except requests.RequestException:
                pass
            time.sleep(2 ** attempt)
        else:
            out[n] = None                                   # fail closed: unknown start -> registry evidence not used
        time.sleep(0.3)
    return out


def main(S):
    S = Path(S); recs = []
    for tag in POOLS:
        P = pd.read_parquet(ROOT / f"data/processed/pools_{tag}.parquet"); k = 0
        for rid, g in P.groupby("review_id"):
            g = g.sample(frac=1, random_state=0)
            for c0 in range(0, len(g), 40):
                ch = g.iloc[c0:c0 + 40]
                A = json.loads((S / f"{tag}_A" / f"out_{k:02d}.json").read_text(encoding="utf-8")); B = json.loads((S / f"{tag}_B" / f"out_{k:02d}.json").read_text(encoding="utf-8"))
                lines = (S / f"{tag}_A" / f"in_{k:02d}.jsonl").read_text(encoding="utf-8").splitlines(); crit = json.loads(lines[0])["criteria"]
                assert [json.loads(l)["pmid"] for l in lines[1:]] == [str(x) for x in ch.pmid], f"{tag} batch {k} order mismatch"
                for x in ch.itertuples():
                    p = str(x.pmid)
                    recs.append(dict(tag=tag, rid=rid, pmid=p, label=int(x.label), A=A[p][0], B=B[p][0], title=x.title or "", abstract=x.abstract or "", year=x.year, criteria=crit))
                k += 1
    d = pd.DataFrame(recs); d["excl"] = (d.A < 25) & (d.B < 25); kept = d[~d.excl].copy()
    ev = {}
    for r in kept.itertuples():
        f = EV / f"epmc_{r.pmid}.json"
        ev[r.pmid] = json.loads(f.read_text(encoding="utf-8")) if f.exists() else None
    assert sum(ev[p] is not None for p in kept.pmid) > 0.9 * len(kept), "evidence cache is incomplete: finish scripts/43 first"   # count rows: one PMID can sit in several reviews
    ncts = {n for v in ev.values() if v for n in v["ncts"] if (EV / f"ct_{n}.json").exists()}
    st = start_years(ncts)
    rows, band = [], []
    for r in kept.itertuples():
        e = ev[r.pmid] or {}; cards = []
        for n in e.get("ncts", []):
            f = EV / f"ct_{n}.json"
            if not f.exists(): continue
            try: py = int(float(r.year))
            except (TypeError, ValueError): py = None
            if rl.classify_link(py, st.get(n), ["RESULT"], True) != "validated": continue      # number printed in the paper + date rule
            cards.append(json.loads(f.read_text(encoding="utf-8")))
        ft = None
        if e.get("pmcid"):
            f = EV / f"ft_{e['pmcid']}.json"
            if f.exists(): ft = json.loads(f.read_text(encoding="utf-8")).get("methods") or None
        rows.append(dict(id=f"{r.rid}|{r.pmid}", tag=r.tag, label=r.label, has_registry=bool(cards), has_ft=bool(ft), cards=cards, methods=ft))
    X = pd.DataFrame(rows); kept = kept.reset_index(drop=True); X = X.reset_index(drop=True)
    kept["has_registry"], kept["has_ft"], kept["id"] = X.has_registry, X.has_ft, X.id
    kept["band"] = kept.has_registry | kept.has_ft
    inc = d[d.label == 1]; flagged = inc[inc.apply(lambda r: nonma(r.title, r.abstract), axis=1)]
    cov = dict(pool_records=len(d), pool_includes=int(d.label.sum()), kept_by_U=len(kept), kept_includes=int(kept.label.sum()), lost_by_U_includes=int(((d.label == 1) & d.excl).sum()),
               with_registry=int(kept.has_registry.sum()), with_fulltext=int(kept.has_ft.sum()), in_band=int(kept.band.sum()), band_includes=int(kept[kept.band].label.sum()),
               flagged_nonma_includes=[dict(rid=r.rid, pmid=r.pmid, title=r.title[:110]) for r in flagged.itertuples()])
    (ROOT / "outputs/al_coverage.json").write_text(json.dumps(cov, indent=1), encoding="utf-8"); print(json.dumps(cov, indent=1))
    assert not RUN.exists(), f"{RUN} exists; refusing to overwrite a run"
    RUN.mkdir(parents=True); KEY.mkdir(parents=True, exist_ok=True)
    B = kept[kept.band].reset_index(drop=True); C = X.set_index("id")
    nonma_ids = {f"{r.rid}|{r.pmid}" for r in flagged.itertuples()}
    pd.DataFrame([dict(id=r.id, label=r.label, flag_nonma=r.id in nonma_ids, tag=r.tag) for r in B.itertuples()]).to_csv(KEY / "band.csv", index=False)
    k = 0
    for rid, g in B.groupby("rid"):
        for c0 in range(0, len(g), PER_FILE):
            lines = [json.dumps(dict(criteria=g.criteria.iloc[0]), ensure_ascii=False)]
            for x in g.iloc[c0:c0 + PER_FILE].itertuples():
                row = C.loc[x.id]; evd = {}
                if row.cards:
                    c = row.cards[0]; evd["registry"] = dict(nct=c.get("nct"), title=c.get("title"), conditions=c.get("conditions"), design=c.get("design"), allocation=c.get("allocation"), arms=c.get("arms"),
                                                              interventions=c.get("interventions"), eligibility=(c.get("eligibility") or "")[:2500], primary_outcomes=c.get("primary"))
                if row.methods: evd["fulltext_methods"] = row.methods[:5000]
                lines.append(json.dumps(dict(id=x.id, title=x.title, abstract=(x.abstract or "")[:2500], evidence=evd), ensure_ascii=False))
            (RUN / f"in_{k:02d}.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8"); k += 1
    print(f"wrote {k} files for {len(B)} records to {RUN}")


if __name__ == "__main__":
    main(sys.argv[1])
