"""Do harvested PMIDs point to a paper about the module's drug? Fetches title+abstract from PubMed and flags records naming no drug term. Writes outputs/hf1_pmid_check.json."""
import csv, io, json, re, sys, time
from pathlib import Path
import xml.etree.ElementTree as ET
import requests

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
ROOT = Path(__file__).resolve().parents[1]; H = ROOT / "data/raw/hf1"
DRUG = {"ivabradine": r"ivabradin|i\(?f\)?[- ]current|\bif[- ]channel|procoralan|s[- ]?16257",
        "sglt2": r"sglt|gliflozin|sodium[- ]glucose",
        "iron": r"\biron\b|ferric|ferrous|isomaltoside|derisomaltose|an[ae]mi"}
out = {}
for mod, pat in DRUG.items():
    rows = list(csv.DictReader(open(H / mod / "studies.csv", encoding="utf-8-sig")))
    if mod == "sglt2":
        rows = [x for x in rows if x["sglt2_study"] == "yes"]
    pm = sorted({x["report_pmid"].strip() for x in rows if x["report_pmid"].strip().isdigit()})
    text = {}
    for i in range(0, len(pm), 150):
        r = requests.post("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", data=dict(db="pubmed", id=",".join(pm[i:i + 150]), retmode="xml"), timeout=90, headers={"User-Agent": "research-screening-client"})
        r.raise_for_status()
        for a in ET.fromstring(r.content):
            p = a.findtext(".//PMID"); title = "".join(a.find(".//ArticleTitle").itertext()) if a.find(".//ArticleTitle") is not None else ""
            body = " ".join("".join(e.itertext()) for e in a.iter() if e.tag in ("AbstractText", "Keyword", "NameOfSubstance", "DescriptorName"))
            text[p] = (title, body)
        time.sleep(0.5)
    flag = [dict(pmid=p, title=text.get(p, ("NOT RETURNED", ""))[0][:110], labels=sorted({x["study_label"] for x in rows if x["report_pmid"].strip() == p}))
            for p in pm if not re.search(pat, " ".join(text.get(p, ("", ""))), re.I)]
    out[mod] = dict(checked=len(pm), flagged=flag)
    print("==", mod, "checked", len(pm), "flagged", len(flag))
    for f in flag:
        print("  ", f["pmid"], f["labels"][:2], "|", f["title"])
(ROOT / "outputs/hf1_pmid_check.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
