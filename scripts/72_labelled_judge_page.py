"""Disputed-record judging page in the layout of the hf-living-atlas screening page (record left, numbered rules right, lines from marked words).
Reads the atlas template read-only and the items built by scripts/71. Writes data/raw/hf_judge/judge_labelled.html (holds abstracts; not committed).
Usage: python scripts/72_labelled_judge_page.py [path/to/hf-living-atlas]"""
import csv, importlib.util, json, re, sys
from pathlib import Path

R = Path(__file__).resolve().parents[1]; OUT = R / "data/raw/hf_judge"
ATLAS = Path(sys.argv[1]) if len(sys.argv) > 1 else R.parent / "hf-living-atlas"
sys.dont_write_bytecode = True                                         # leave the other project untouched
spec = importlib.util.spec_from_file_location("atlas", ATLAS / "scripts/build_screening.py"); A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
BASE = {r["n"]: r for r in A.RULES}


def rule(n, title, ask, button, yes=None, warn=None, hint=None):
    d = dict(n=n, title=title, ask=ask, button=button, reason=button.lower(), yes=yes, warn=warn)
    if hint:
        d["hint"] = hint
    return d


def rules(pop, drug, design=None):
    return [pop, drug, design or BASE[3], BASE[4], BASE[5]]


HF = BASE[1]
HFRULES = {
    "ivabradine": rules(HF, rule(2, "Ivabradine", "Is ivabradine a treatment being tested?", "No ivabradine", r"ivabradine|procoralan")),
    "sglt2": rules(HF, rule(2, "SGLT2 inhibitor", "Is an SGLT2 inhibitor being tested?", "No SGLT2 inhibitor", r"sglt-?2|\w+gliflozin|sodium[- ]glucose")),
    "iron": rules(HF, BASE[2]),
    "arni": rules(HF, rule(2, "ARNI (sacubitril/valsartan)", "Is sacubitril/valsartan being tested?", "No ARNI", r"sacubitril|LCZ ?696|\bARNIs?\b|neprilysin", r"omapatrilat")),
}
HCM = rule(1, "Hypertrophic cardiomyopathy", "Are the people in it patients with hypertrophic cardiomyopathy?", "Not hypertrophic cardiomyopathy", r"hypertrophic (?:obstructive )?cardiomyopathy|\bo?n?HCM\b")
CMI = rule(2, "Heart myosin inhibitor", "Is mavacamten, aficamten or another cardiac myosin inhibitor tested?", "No myosin inhibitor", r"mavacamten|aficamten|myosin inhibitors?")
SG = r"sglt-?2|\w+gliflozin|sodium[- ]glucose|glp-?1|glucagon-like|\w+glutide|exenatide|tirzepatide"
PREDM = rule(1, "Risk of diabetes", "Adults with prediabetes or at high risk, not yet diabetic?", "Not at-risk adults", r"pre-?diabet\w*|impaired (?:glucose|fasting)\w*|overweight|obes\w+|high[- ]risk", r"(?:with )?type 2 diabetes")
PREDRUG = rule(2, "SGLT2 or GLP-1 drug", "Is an SGLT2 inhibitor or GLP-1 drug tested, to prevent or delay diabetes?", "No SGLT2 or GLP-1 drug", SG)
AL = {
    "PMC11848667": rules(HCM, CMI),
    "PMC13354381": rules(HCM, rule(2, "Mavacamten vs placebo", "Is mavacamten compared with placebo?", "No mavacamten comparison", r"mavacamten|placebo")),
    "PMC12873658": rules(HCM, CMI, rule(3, "Heart scan results", "Does it report echo measures of heart structure or function? (This review does not require randomisation.)", "No echo results", r"echocardiograph\w*|LVOT|wall thickness|ejection fraction|left atri\w+|diastolic")),
    "PMC12515520": rules(rule(1, "Type 2 diabetes", "Adults with type 2 diabetes that is not controlled?", "Not type 2 diabetes", r"type 2 diabetes|\bT2DM?\b"),
                         rule(2, "New drug vs insulin", "Is a GLP-1 drug, DPP-4 or SGLT2 inhibitor compared with insulin?", "No comparison with insulin", r"insulin|\w+gliptin|DPP-?4|" + SG)),
    "PMC12577940": rules(HF, rule(2, "SGLT2 inhibitor", "The title says dapagliflozin; the methods say SGLT2 inhibitors. Is one tested?", "No SGLT2 inhibitor", r"dapagliflozin|sglt-?2|\w+gliflozin|sodium[- ]glucose"),
                         rule(3, "Trial or cohort study", "A randomised trial or a cohort study? (This review accepts both.)", "Neither trial nor cohort", r"randomi[sz]\w*|placebo|cohort|registry|observational", r"case reports?|case series|single[- ]arm")),
    "PMC12588854": rules(PREDM, PREDRUG),
    "PMC12727544": rules(PREDM, PREDRUG, dict(BASE[3], hint="The criteria shown do not say trials only: use your judgement.")),
    "PMC13408383": rules(rule(1, "Coronary artery disease", "Patients treated for coronary artery disease?", "Not coronary disease", r"coronary (?:artery )?disease|coronary|in-stent restenosis|de novo"),
                         rule(2, "Limus vs paclitaxel balloon", "Is a limus-coated balloon compared with a paclitaxel-coated one?", "Not this comparison", r"sirolimus|limus|paclitaxel|drug[- ]coated balloons?")),
    "PMC9560511": rules(rule(1, "Femoropopliteal artery", "Disease of the femoral or popliteal leg arteries?", "Not femoropopliteal arteries", r"femoro-?popliteal|superficial femoral|popliteal", r"bypass (?:vein )?grafts?|below[- ]the[- ]knee|infrapopliteal"),
                        rule(2, "Paclitaxel-coated device", "Is a paclitaxel-coated balloon or stent used?", "No paclitaxel device", r"paclitaxel|drug[- ](?:coated|eluting)"),
                        rule(3, "Safety results", "Does it report deaths or safety over follow-up? (The criteria shown do not state a design.)", "No safety results", r"mortality|deaths?|died|safety")),
}

old = (OUT / "judge.html").read_text(encoding="utf-8")
items = json.loads(re.search(r"const ITEMS=(\[.*?\]), KEY=", old, re.S).group(1))
key = {r["item"]: r for r in csv.DictReader(open(OUT / "key.csv", encoding="utf-8"))}
review_of = {}                                                  # keyed on (PMID, criteria): one PMID can be screened for several reviews
for f in sorted((R / "data/raw/evid2_run").glob("in_*.jsonl")):
    lines = f.read_text(encoding="utf-8").splitlines(); crit = json.loads(lines[0])["criteria"]
    for line in lines[1:]:
        rv, p = json.loads(line)["id"].split("|")
        assert review_of.setdefault((p, crit), rv) == rv, f"two reviews share PMID {p} and criteria"


def sections(text):
    parts = re.split(r"(?:^|(?<=\s))([A-Z][A-Z /&,]{3,40}):\s", text)
    out = [["Abstract", parts[0].strip()]] if parts[0].strip() else []
    return out + [[parts[i].strip().capitalize(), parts[i + 1].strip()] for i in range(1, len(parts) - 1, 2)]


data = []
for x in items:
    src = key[str(x["n"])]["source"]
    if src == "AL":
        rv = review_of[x["pmid"], x["c"]]; rl = AL[rv]; title = x["c"].split("REVIEW TITLE:")[1].split("\n")[0].strip()
        q = f"Should this be an included study of the review “{title}”"; full = x["c"]
    else:
        rl = HFRULES[src]; q = x["q"]; full = x["c"]
    data.append(dict(id=f"{x['n']}-{x['pmid']}", source="PubMed", url=f"https://pubmed.ncbi.nlm.nih.gov/{x['pmid']}/", title=x["t"], meta=q,
                     sections=sections(x["a"]) + [["Full criteria", full]], rules=rl))

page = A.PAGE


def sub(old_s, new_s, count=1):
    global page
    assert page.count(old_s) == count, (page.count(old_s), old_s)
    page = page.replace(old_s, new_s)


sub("<title>HF-14 screening: __NAME__</title>", "<title>Judge disputed records</title>")
sub("<header><b>IV iron · __NAME__</b>", "<header><b>Disputed records</b>")
sub(", RULES=__RULES__, PRACTICE=__PRACTICE__;", ", PRACTICE=false;\nlet RULES=[];")
sub('const patterns=[];for(const r of RULES)for(const kind of ["warn","yes"])if(r[kind])patterns.push({n:r.n,kind,src:r[kind]});\nconst MARK=new RegExp(patterns.map(p=>"("+p.src+")").join("|"),"gi");',
    'let patterns=[],MARK=null;\nfunction useRules(rs){RULES=rs;patterns=[];for(const r of RULES)for(const kind of ["warn","yes"])if(r[kind])patterns.push({n:r.n,kind,src:r[kind]});\n  MARK=new RegExp(patterns.map(p=>"("+p.src+")").join("|"),"gi")}')
sub("const r=list[i],a=ans[r.id];\n  const isRandom=RANDOM.test(r.title+\" \"+r.meta);", "const r=list[i],a=ans[r.id];useRules(r.rules);\n  const isRandom=RANDOM.test(r.title);")
sub('marked(m,r.meta,"title",isRandom);', 'm.textContent=r.meta;m.style.cssText="font-size:15px;color:#111;font-weight:700;background:#eef3fb;padding:6px 8px;border-radius:6px";')
sub('head==="Who can take part"||head==="Secondary outcomes"){', 'head==="Who can take part"||head==="Secondary outcomes"||head.startsWith("Full criteria")){')
sub("IV and tablet iron both mentioned. Did any group get IV iron as the tested treatment?", "A matching word and a warning word are both marked: check which applies.")
sub('["hf14v2",BATCH,', '["disputed1",BATCH,', 2)
sub('localStorage.setItem("hf14v2:name",', 'localStorage.setItem("disputed1:name",')
sub('localStorage.getItem("hf14v2:name")||""', 'localStorage.getItem("disputed1:name")||"reader"')
page = page.replace('"hf14v2"', '"disputed1"')
sub("a.download=`HF14_${BATCH}_", "a.download=`disputed_${BATCH}_")
sub("then send it to the study coordinator.", "then tell Claude it is saved.")
sub('else $("steps").hidden=true;', "")
sub('<a href="START-HERE.html" target="_blank">Help</a>', "")
page = page.replace("__CSS__", A.CSS).replace("__NAME__", "set1").replace("__DATA__", A.embed(data))
assert "hf14" not in page and "__" not in page.split("const BATCH")[0]
(OUT / "judge_labelled.html").write_text(page, encoding="utf-8")
print(len(data), "records;", sum(key[d["id"].split("-")[0]]["source"] == "AL" for d in data), "review-based")
