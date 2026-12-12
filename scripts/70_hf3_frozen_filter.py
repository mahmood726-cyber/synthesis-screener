"""HF3 (docs/hf_ivabradine_pilot_preregistration.md): frozen design filter F on the untouched ARNI module; development modules reported alongside. No AI scoring.
Usage: python scripts/70_hf3_frozen_filter.py  -> outputs/hf3_report.json"""
import importlib.util, json, re, sys
from pathlib import Path
import requests, xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.argv.append("--corrected")                                       # development modules without the two wrong PMIDs
spec = importlib.util.spec_from_file_location("hf1", ROOT / "scripts/67_hf1_analysis.py"); h = importlib.util.module_from_spec(spec); spec.loader.exec_module(h)
F = '"Randomized Controlled Trial"[pt] OR "Clinical Trial"[pt] OR random*[tiab] OR placebo[tiab] OR trial[ti]'
h.MODULES["arni"] = "HF-04"
h.EXTRA["arni"] = 'sacubitril[nm] OR "sacubitril and valsartan sodium hydrate drug combination"[nm] OR "Neprilysin/antagonists and inhibitors"[Mesh] OR sacubitril[ot] OR LCZ696[ot]'
_rct = h.is_rct_row
h.is_rct_row = lambda mod, x: x["design"].strip().lower() == "rct" if mod == "arni" else _rct(mod, x)


def naming_no_drug(pmids):
    """PMIDs whose title/abstract/indexing never names the drug: possible wrong numbers, listed for inspection."""
    out, p = [], sorted(pmids)
    for i in range(0, len(p), 150):
        r = requests.post(h.E + "efetch.fcgi", data=dict(db="pubmed", id=",".join(p[i:i + 150]), retmode="xml"), timeout=90, headers={"User-Agent": "research-screening-client"}); r.raise_for_status()
        for a in ET.fromstring(r.content):
            if not re.search(r"sacubitril|neprilysin|lcz ?696|\barni\b|entresto", " ".join(a.itertext()), re.I):
                out.append(dict(pmid=a.findtext(".//PMID"), title="".join(a.find(".//ArticleTitle").itertext())[:110]))
    return out


res = {"filter": F}
for mod in ["arni", "ivabradine", "sglt2", "iron"]:
    S, rows = h.studies(mod); R = h.reviews(mod); top = R[-1][0]; broad, mesh = h.queries(mod)
    allp = {p for s in S for p in s["pmids"]}; real = h.check_pmids(allp)
    for s in S:
        s["pmids"] &= real
    ref = [s for s in S if s["hf"] and s["inc"]]; withp = [s for s in ref if s["pmids"]]
    qb, qm, qf = h.esearch(broad, hi=top), h.esearch(mesh, hi=top), h.esearch(f"({mesh}) AND ({F})", hi=top)
    in_qm = [s for s in withp if s["pmids"] & qm]
    lost = [dict(labels=sorted(s["labels"]), pmids=sorted(s["pmids"])) for s in in_qm if not s["pmids"] & qf]
    res[mod] = dict(role="test" if mod == "arni" else "development", reviews=len(R), ceiling=str(top), ref_studies=len(ref), ref_without_pmid=len(ref) - len(withp),
                    missed_by_q_broad=[sorted(s["labels"]) for s in withp if not s["pmids"] & qb], missed_by_q_mesh=[sorted(s["labels"]) for s in withp if not s["pmids"] & qm],
                    F1_kept=len(in_qm) - len(lost), F1_of=len(in_qm), lost_by_filter=lost, q_broad=len(qb), q_mesh=len(qm), filtered=len(qf), F2_share_of_broad=len(qf) / len(qb))
    if mod == "arni":
        res[mod]["pmids_naming_no_drug"] = naming_no_drug({p for s in ref for p in s["pmids"]})
(ROOT / "outputs/hf3_report.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
print(json.dumps(res, indent=1))
