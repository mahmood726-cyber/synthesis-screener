"""Resolve every reference in manuscript.md against Crossref (DataCite for data sets) and, where a PMID is given,
PubMed. Compares title, first author, year, volume, first page and DOI. No e-mail address or other personal
detail is sent. Writes results/reference_check.json.  Usage: python -X utf8 verify_references.py"""
import hashlib
import html
import json
import re
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "reference-check/1.0"}


def get(url):
    last = None
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return json.loads(r.read().decode("utf-8"))
        except Exception as e:  # bounded retry
            last = e
            time.sleep(2 + 2 * attempt)
    return {"_error": str(last)}


def norm(s):
    s = re.sub(r"<[^>]+>", " ", html.unescape(s))
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", s.lower())


def references(text):
    block = text.split("\n## References\n", 1)[1]
    return [(int(m.group(1)), m.group(2).strip()) for m in re.finditer(r"^(\d+)\. (.+)$", block, re.M)]


# Numbers the text takes from other papers, looked for in their PubMed abstracts
CITED = {"31972274": ["86.6%", "97.5%"], "31253092": ["5%", "0 to 58%"], "38768452": ["94.6", "99.8", "2.2", "46.6"],
         "42767575": ["0.902", "99%", "3434", "financial interest"],
         "39993313": ["48 425", "10 SRs", "97.7%", "85.2%"], "40119675": ["23", "119 695", "0.756", "1.000", "0.004", "0.096", "Claude"],
         "40068152": ["6 thoracic", "0.73", "Claude-3.5", "Gemini"], "39169386": ["three databases", "Claude 3"],
         "41831731": ["63", "0.92"]}


def cited_numbers():
    out = {}
    for pmid, numbers in CITED.items():
        url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=" + pmid
        for attempt in range(5):  # bounded retry: NCBI limits request rate
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                    text = " ".join(r.read().decode("utf-8").split()).replace("\u00b7", ".")
                break
            except urllib.error.HTTPError:
                if attempt == 4:
                    raise
                time.sleep(5 * (attempt + 1))
        out[pmid] = {n: bool(re.search(r"(?<![\d.])" + re.escape(n) + r"(?!\d)", text)) for n in numbers}
        time.sleep(0.6)
    (ROOT / "results" / "cited_numbers.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("cited numbers:", out)


def main():
    text = (ROOT / "manuscript.md").read_text(encoding="utf-8")
    out = []
    for n, ref in references(text):
        doi = re.search(r"doi:(10\.\S+?)\.(?:\s|$)", ref).group(1)
        pm = re.search(r"PMID: (\d+)", ref)
        rec = dict(n=n, doi=doi, pmid=pm.group(1) if pm else None,
                   sha=hashlib.sha256(ref.encode()).hexdigest()[:16], problems=[])
        nref = norm(ref)
        c = get("https://api.crossref.org/works/" + urllib.parse.quote(doi))
        if "message" in c:
            m = c["message"]
            rec["source"] = "Crossref"
            title = (m.get("title") or [""])[0]
            fam = (m.get("author") or [{}])[0].get("family", "")
            years = {p["date-parts"][0][0] for k in ("issued", "published-print", "published-online", "published")
                     if (p := m.get(k)) and p.get("date-parts") and p["date-parts"][0][0]}
            vol, page = m.get("volume"), (m.get("page") or m.get("article-number") or "")
        else:
            d = get("https://api.datacite.org/dois/" + urllib.parse.quote(doi))
            a = d.get("data", {}).get("attributes")
            if not a:
                rec["problems"].append("DOI not resolved: " + str(c.get("_error")))
                out.append(rec)
                continue
            rec["source"] = "DataCite"
            title = a["titles"][0]["title"]
            fam = (a.get("creators") or [{}])[0].get("familyName") or (a.get("creators") or [{}])[0].get("name", "")
            years, vol, page = {a.get("publicationYear")}, None, ""
        rec.update(title=title, first_author=fam, years=sorted(years), volume=vol, page=page)
        if norm(title) not in nref:
            rec["problems"].append("title differs")
        if norm(fam.split(",")[0]) not in norm(ref.split(".")[0]):
            rec["problems"].append("first author differs")
        if not any(str(y) in ref for y in years):
            rec["problems"].append("year differs")
        if vol and vol not in ref:
            rec["problems"].append(f"volume differs ({vol})")
        first = page.split("-")[0] if page else ""
        if first and first not in ref:
            rec["problems"].append(f"first page differs ({page})")
        if pm:
            e = get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&retmode=json&id=" + pm.group(1))
            r = e.get("result", {}).get(pm.group(1))
            if not r or "title" not in r:
                rec["problems"].append("PMID not resolved: " + str(e.get("_error")))
            else:
                ids = {i["idtype"]: i["value"] for i in r.get("articleids", [])}
                rec["pubmed_title"] = r["title"]
                if ids.get("doi", "").lower() != doi.lower():
                    rec["problems"].append(f"PubMed DOI differs ({ids.get('doi')})")
                if norm(r["title"]) not in nref:
                    rec["problems"].append("PubMed title differs")
                pg = r.get("pages", "").split("-")[0]
                if pg and pg in ref:  # PubMed pagination matches: keep the Crossref difference as a note only
                    rec["notes"] = [p for p in rec["problems"] if p.startswith("first page")]
                    rec["problems"] = [p for p in rec["problems"] if not p.startswith("first page")]
                if r.get("volume") and r["volume"] not in ref:
                    rec["problems"].append("PubMed volume differs")
        out.append(rec)
        print(n, rec["source"] if "source" in rec else "?", rec["problems"] or "ok")
        time.sleep(0.6)
    (ROOT / "results" / "reference_check.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    print(len(out), "references;", sum(bool(r["problems"]) for r in out), "with a difference")


if __name__ == "__main__":
    main()
    cited_numbers()
