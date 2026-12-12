"""Blind judging page for disputed records (docs/disputed_records_judging.md). Writes data/raw/hf_judge/{judge.html,key.csv} (not committed).
Usage: python scripts/71_build_disputed_judge_page.py"""
import csv, html, json, random, re
from pathlib import Path
import requests, xml.etree.ElementTree as ET
import pandas as pd

R = Path(__file__).resolve().parents[1]; H = R / "data/raw/hf1"; OUT = R / "data/raw/hf_judge"
MOD = {"ivabradine": ("HF-09", "ivabradine"), "sglt2": ("HF-07", "an SGLT2 inhibitor"), "iron": ("HF-14", "intravenous iron"), "arni": ("HF-04", "sacubitril/valsartan (ARNI)")}
DROPPED = {"ivabradine": ["28408104", "24765517", "28342497", "30686494", "28541596"], "sglt2": ["38511517"], "iron": ["28701470", "32518682"], "arni": ["35774049", "34321170"]}
CONTROLS_HF = {"ivabradine": 3, "sglt2": 1, "iron": 2, "arni": 1}                # reference studies the filters kept
rng = random.Random(20261212)


def protocol_question(mod):
    lines = (H / "protocol_v0.2.txt").read_text(encoding="utf-8").splitlines()
    i = next(n for n, l in enumerate(lines) if l.strip().startswith(MOD[mod][0] + " —") and "Draft" in l)
    i = next(n for n in range(i, len(lines)) if lines[n].strip() == "Clinical question and eligibility")
    return lines[i + 1].strip()


def pubmed(pmids):
    r = requests.post("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi", data=dict(db="pubmed", id=",".join(pmids), retmode="xml"), timeout=90, headers={"User-Agent": "research-screening-client"}); r.raise_for_status()
    out = {}
    for a in ET.fromstring(r.content):
        ab = "\n".join((f"{e.get('Label')}: " if e.get("Label") else "") + "".join(e.itertext()) for e in a.findall(".//AbstractText"))
        out[a.findtext(".//PMID")] = ("".join(a.find(".//ArticleTitle").itertext()), ab)
    return out


items = []                                                                      # (id, pmid, group, question, criteria, title, abstract)
want = {}
for mod, drop in DROPPED.items():
    rows = list(csv.DictReader(open(H / mod / "studies.csv", encoding="utf-8-sig")))
    pool = sorted({x["report_pmid"].strip() for x in rows if x["status"] == "included" and x["population_has_clinical_HF"] == "yes" and x["report_pmid"].strip().isdigit()
                   and (x.get("design", "rct").lower() == "rct") and x.get("sglt2_study", "yes") == "yes"} - set(drop) - {"7682045", "7869391"})
    want[mod] = [(p, "dropped") for p in drop] + [(p, "control_kept_reference") for p in rng.sample(pool, CONTROLS_HF[mod])]
T = pubmed([p for v in want.values() for p, _ in v])
for mod, v in want.items():
    for p, g in v:
        items.append(dict(pmid=p, group=g, source=mod, question=f"Is this a randomised trial of {MOD[mod][1]} in adults with heart failure that should be included?",
                          criteria="Your protocol: " + protocol_question(mod) + " Randomised parallel-group trials only (master protocol, section 3).", title=T[p][0], abstract=T[p][1]))

recs, D = {}, {}
for f in sorted((R / "data/raw/evid2_run").glob("in_*.jsonl")):
    L = f.read_text(encoding="utf-8").splitlines(); crit = json.loads(L[0])["criteria"]
    for l in L[1:]:
        x = json.loads(l); recs[x["id"]] = dict(x, criteria=crit)
    D.update({k: int(v[0]) for k, v in json.loads(f.with_name(f.name.replace("in_", "out_").replace(".jsonl", ".json")).read_text(encoding="utf-8")).items()})
key = pd.read_csv(R / "data/raw/evid2_key/band.csv")
lost = sorted(key[(key.label == 1) & key.id.map(D).lt(25)].id)
ctl = rng.sample(sorted(key[(key.label == 0) & key.id.map(D).lt(25)].id), 3) + rng.sample(sorted(key[(key.label == 1) & key.id.map(D).ge(25)].id), 3)
for i in lost + ctl:
    x = recs[i]; g = "dropped" if i in lost else ("control_D_dropped_nonincluded" if D[i] < 25 else "control_D_kept_included")
    items.append(dict(pmid=i.split("|")[1], group=g, source="AL", question="Should this record be an included study of the review described below?", criteria=x["criteria"], title=x["title"], abstract=x["abstract"]))

rng.shuffle(items)
OUT.mkdir(parents=True, exist_ok=True)
with open(OUT / "key.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["item", "pmid", "source", "group"])
    for n, x in enumerate(items, 1):
        w.writerow([n, x["pmid"], x["source"], x["group"]])
shown = [dict(n=n, pmid=x["pmid"], q=x["question"], c=x["criteria"], t=x["title"], a=x["abstract"] or "(no abstract on PubMed)") for n, x in enumerate(items, 1)]
data = json.dumps(shown, ensure_ascii=False).replace("<", "\\u003c")
page = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Judge disputed records</title>
<style>body{font:17px/1.55 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:16px 16px 120px;background:#fff;color:#111}
.card{border:1px solid #ccc;border-radius:8px;padding:14px 16px;margin:18px 0}.q{font-weight:700}.a{white-space:pre-wrap}details{margin:8px 0;color:#333}summary{cursor:pointer}
button{font:inherit;padding:8px 14px;margin:6px 8px 0 0;border:1px solid #555;border-radius:6px;background:#fff;color:#111;cursor:pointer}button.on{background:#0b57d0;border-color:#0b57d0;color:#fff}
input{font:inherit;width:100%;box-sizing:border-box;margin-top:8px;padding:6px}#bar{position:fixed;bottom:0;left:0;right:0;background:#f2f2f2;border-top:1px solid #bbb;padding:8px 16px;text-align:center}
textarea{width:100%;box-sizing:border-box;height:120px;margin-top:8px}</style></head><body>
<h1>Judge these records</h1><p>For each one, choose using only the question, the criteria and the record. There is no AI advice here. Some are controls. Your answers are saved in this browser; when finished press <b>Download answers</b>.</p>
<div id="list"></div><textarea id="out" hidden aria-label="Answers as text"></textarea>
<div id="bar"><span id="count"></span> <button id="dl">Download answers</button></div>
<script>
const ITEMS=__DATA__, KEY="disputed-judge-20261212";
let S={}; try{S=JSON.parse(localStorage.getItem(KEY))||{}}catch(e){}
const el=(tag,text,cls)=>{const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e};
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}count()};
const count=()=>{document.getElementById("count").textContent=ITEMS.filter(x=>S[x.n]&&S[x.n].v).length+" of "+ITEMS.length+" answered"};
for(const x of ITEMS){const d=el("div",undefined,"card");d.appendChild(el("div",x.n+". "+x.q,"q"));
 const c=el("details");c.appendChild(el("summary","Criteria"));c.appendChild(el("div",x.c,"a"));d.appendChild(c);
 d.appendChild(el("h3",x.t));d.appendChild(el("div",x.a,"a"));
 const l=el("a","Open in PubMed");l.href="https://pubmed.ncbi.nlm.nih.gov/"+encodeURIComponent(x.pmid)+"/";l.target="_blank";l.rel="noopener";d.appendChild(l);d.appendChild(el("br"));
 for(const v of ["Eligible","Not eligible","Unsure"]){const b=el("button",v);if(S[x.n]&&S[x.n].v===v)b.className="on";
  b.onclick=()=>{S[x.n]=Object.assign({},S[x.n],{v});d.querySelectorAll("button").forEach(o=>o.className="");b.className="on";save()};d.appendChild(b)}
 const i=el("input");i.placeholder="Note (optional)";i.value=(S[x.n]&&S[x.n].note)||"";i.oninput=()=>{S[x.n]=Object.assign({},S[x.n],{note:i.value});save()};d.appendChild(i);
 document.getElementById("list").appendChild(d)}
const cell=s=>{s=String(s||"");if(/^[=+@\\t\\r-]/.test(s))s="'"+s;return '"'+s.replace(/"/g,'""')+'"'};
document.getElementById("dl").onclick=()=>{const csv=["item,pmid,judgement,note"].concat(ITEMS.map(x=>[x.n,x.pmid,cell(S[x.n]&&S[x.n].v),cell(S[x.n]&&S[x.n].note)].join(","))).join("\\r\\n");
 const t=document.getElementById("out");t.hidden=false;t.value=csv;const a=el("a");a.href=URL.createObjectURL(new Blob([csv],{type:"text/csv"}));a.download="disputed_answers.csv";document.body.appendChild(a);a.click();a.remove()};
count();
</script></body></html>"""
(OUT / "judge.html").write_text(page.replace("__DATA__", data), encoding="utf-8")
print(len(items), "items;", sum(x["group"] == "dropped" for x in items), "disputed;", len({x["pmid"] for x in items}), "distinct PMIDs;", sum(not x["abstract"] for x in items), "without abstract")
