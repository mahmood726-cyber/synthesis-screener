"""AJ: known-trial sorting step on fresh trials (docs/known_trials_preregistration.md). Cached, resumable, fails closed."""
import json
import random
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from cardiotitan.known_trials import linked_trials  # noqa: E402

CACHE = ROOT / "data" / "raw" / "known_trials_test"
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
CONDITION = "cardiovascular disease OR heart failure OR coronary disease OR atrial fibrillation OR hypertension OR stroke"
GLP1 = re.compile(r"glutide|exenatide|lixisenatide|GLP-1|tirzepatide", re.I)


def get(url, name, parse):
    path = CACHE / name
    if path.exists():
        return parse(path.read_bytes())
    for attempt in range(6):
        try:
            time.sleep(0.4)
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "synthesis-screener"}), timeout=60) as r:
                raw = r.read()
            value = parse(raw)  # a garbled reply raises here and is not cached
            path.write_bytes(raw)
            return value
        except Exception as error:
            last = error
            time.sleep(2 ** attempt)
    raise SystemExit(f"FAIL: {name}: {last}")


def trials():
    base = {"query.cond": CONDITION, "filter.overallStatus": "COMPLETED", "pageSize": "1000",
            "filter.advanced": "AREA[StudyType]INTERVENTIONAL AND AREA[DesignAllocation]RANDOMIZED AND AREA[EnrollmentCount]RANGE[1000,MAX]",
            "fields": "protocolSection.identificationModule,protocolSection.armsInterventionsModule"}
    out, token, page = [], None, 0
    while True:
        query = dict(base, **({"pageToken": token} if token else {}))
        data = get("https://clinicaltrials.gov/api/v2/studies?" + urllib.parse.urlencode(query), f"ctgov_{page}.json", json.loads)
        for s in data["studies"]:
            p = s["protocolSection"]
            acronym = p["identificationModule"].get("acronym", "").strip()
            drugs = [i["name"] for i in p.get("armsInterventionsModule", {}).get("interventions", [])
                     if i.get("type") == "DRUG" and "placebo" not in i["name"].lower()]
            if acronym and drugs and not any(GLP1.search(d) for d in drugs):
                out.append({"nct": p["identificationModule"]["nctId"], "acronym": acronym, "drugs": sorted(set(drugs))[:5]})
        token, page = data.get("nextPageToken"), page + 1
        if not token:
            return sorted(out, key=lambda t: t["nct"])


def search(term, name):
    url = EUTILS + "esearch.fcgi?" + urllib.parse.urlencode({"db": "pubmed", "retmode": "json", "retmax": "200", "term": term, "tool": "synthesis-screener"})
    return get(url, name, lambda raw: json.loads(raw)["esearchresult"]["idlist"])


def fetch(pmids, name):
    url = EUTILS + "efetch.fcgi?" + urllib.parse.urlencode({"db": "pubmed", "retmode": "xml", "id": ",".join(pmids), "tool": "synthesis-screener"})
    records = {}
    for art in get(url, name, ET.fromstring).findall("PubmedArticle"):
        title = art.find(".//ArticleTitle")
        records[art.findtext("MedlineCitation/PMID")] = {
            "title": "".join(title.itertext()) if title is not None else "",
            "ncts": sorted({a.text.strip() for a in art.findall(".//DataBank/AccessionNumberList/AccessionNumber") if a.text and a.text.strip().startswith("NCT")})}
    return records


def term_safe(text):
    return re.sub(r"[\"\[\]()]", " ", text).strip()


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    pool = trials()
    chosen = random.Random(0).sample(pool, 100)
    per_trial, wrong, unknown, found, indexed = [], [], 0, 0, 0
    for t in chosen:
        drugs = " OR ".join(f'"{term_safe(d)}"' for d in t["drugs"])
        by_title = search(f'"{term_safe(t["acronym"])}"[Title] AND ({drugs})', f"{t['nct']}_ti.json")
        by_id = search(f"{t['nct']}[si]", f"{t['nct']}_si.json")
        ids = sorted(set(by_title) | set(by_id))
        records = {}
        for k in range(0, len(ids), 200):
            records.update(fetch(ids[k:k + 200], f"{t['nct']}_fetch{k}.xml"))
        right = bad = 0
        for pmid, r in records.items():
            # Title only: the registration number is hidden from the rule.
            linked = bool(linked_trials({"title": r["title"]}, {t["acronym"]: None}))
            if t["nct"] in r["ncts"]:
                indexed += 1
                found += linked
            if not linked:
                continue
            if not r["ncts"]:
                unknown += 1
            elif t["nct"] in r["ncts"]:
                right += 1
            else:
                bad += 1
                wrong.append({"trial": t["nct"], "acronym": t["acronym"], "pmid": pmid, "title": r["title"], "record_ncts": r["ncts"]})
        per_trial.append((right, bad))
    counts = np.array(per_trial)
    right, bad = int(counts[:, 0].sum()), int(counts[:, 1].sum())
    if right + bad == 0:
        raise SystemExit("FAIL: nothing to score")
    draws = np.random.default_rng(0).integers(0, len(counts), (10000, len(counts)))
    sums = counts[draws].sum(1)
    boot = sums[:, 0] / np.maximum(1, sums.sum(1))
    out = {"trials_eligible": len(pool), "trials_sampled": len(chosen), "trials_with_scored_links": int((counts.sum(1) > 0).sum()),
           "links_right": right, "links_wrong": bad, "share_right": right / (right + bad),
           "ci95": [float(np.quantile(boot, 0.025)), float(np.quantile(boot, 0.975))], "pass_98": bool(right / (right + bad) >= 0.98),
           "indexed_records": indexed, "indexed_found_by_title": found, "linked_unknown_truth": unknown,
           "trials_with_wrong_links": int((counts[:, 1] > 0).sum()), "wrong": wrong}
    (ROOT / "outputs" / "aj_report.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "wrong"}, indent=1))
    for w in wrong:
        print(w["acronym"], "|", w["title"][:110].encode("ascii", "replace").decode())


if __name__ == "__main__":
    main()
