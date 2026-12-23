"""Trace every number in manuscript.md to a saved file, and record which of those files are on GitHub.

1. compute.py is run afresh from the screener project folder; its output must equal results/values.json.
2. Each CLAIM is a phrase or table row built from those values. It must occur in the paper, character for character.
3. Each RECORD is a phrase whose numbers exist only in a written record. The phrase must occur in the paper and the
   stated pattern must occur in the named source file.
4. Every digit group left uncovered by 2 and 3 is a mismatch. Reference numbers, labels, dates of software and author
   identifiers are masked first; the reference list is checked by verify_references.py.
Numbers written as words are checked only where a claim contains them.

results/provenance.md lists every number whose source is a file or commit of the project that is not on GitHub
(compared with origin/master), and whether that number is already stated somewhere on origin/master.

Usage: python -X utf8 verify_numbers.py [screener_dir]     exit code 0 only with 0 mismatches
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import compute  # noqa: E402

ROOT = HERE.parent
DOC = (ROOT / "manuscript.md").read_text(encoding="utf-8")
BEFORE, REST = DOC.split("\n## References\n")
AFTER = REST[REST.index("\n## Appendix 1"):]
BODY = BEFORE + "\n" + AFTER
REFTEXT = REST[:REST.index("\n## Appendix 1")]
MASK = [False] * len(BODY)
BAD, ITEMS = [], []

V = compute.build()
saved = json.loads((ROOT / "results" / "values.json").read_text(encoding="utf-8"))
if saved.get("screen") != V["screen"]:
    BAD.append("results/values.json differs from a fresh computation: "
               + str([k for k in V["screen"] if saved.get("screen", {}).get(k) != V["screen"][k]]))
S = V["screen"]
SCR = compute.SCR

# ------------------------------------------------------------ sources
RUN = "data/raw/llm_runs_scratchpad_90a43036/"
CORPUS = "data/processed/corpus.parquet"
OUT = "outputs/"
A_RAW, B_RAW = [RUN + "llm_sealed", CORPUS], [RUN + "pool_sealed"]
C_RAW, C3_RAW, D_RAW, E_RAW = [RUN + "fresh_A"], [RUN + "fresh_B"], [RUN + "pmc_strict"], [RUN + "real_search"]
A_REG, B_REG = [OUT + "sealed_llm_report.json"], [OUT + "sealed_realistic_report.json"]
AI, AK, AIAK = [OUT + "ai_heart_report.json"], [OUT + "ak_heart_report.json"], [OUT + "ak_pooled_heart_report.json"]
AL = [OUT + "al_report.json"]
COMP, PROG, README = "docs/COMPARISON.md", "PROGRESS.md", "README.md"
P_A, P_B = "docs/llm_sealed_preregistration.md", "docs/llm_sealed_realistic_preregistration.md"
P_AB, P_D, P_E = "docs/llm_fresh_ab_preregistration.md", "docs/llm_pmc_strict_preregistration.md", "docs/llm_real_search_preregistration.md"
P_H1, P_H2 = "docs/llm_heart_cochrane_preregistration.md", "docs/llm_heart_cochrane2_preregistration.md"
P_AL = "docs/llm_full_evidence2_preregistration.md"


def mark(phrase):
    found = False
    for m in re.finditer(re.escape(phrase), BODY):
        found = True
        for i in range(m.start(), m.end()):
            MASK[i] = True
    return found


def c(phrase, src):
    ITEMS.append(("claim", phrase, src))
    if not mark(phrase):
        BAD.append(f"claim not found in paper: {phrase!r}")


def rec(phrase, path, *patterns):
    where = str(path)
    f = path if isinstance(path, Path) else SCR / path
    ITEMS.append(("record", phrase, [] if isinstance(path, Path) else [where]))
    if not mark(phrase):
        BAD.append(f"record phrase not found in paper: {phrase!r}")
    text = " ".join(f.read_text(encoding="utf-8", errors="replace").split())
    for p in patterns:
        if not re.search(p, text):
            BAD.append(f"source {f.name} lacks {p!r} for {phrase!r}")


def git(*args):
    return subprocess.run(["git", "-C", str(SCR), *args], capture_output=True, text=True, encoding="utf-8", errors="replace")


def f1(x):
    return f"{x:.1f}"


def n_(x):
    return f"{x:,}"


def ci(v):
    return f"{f1(v[0])} to {f1(v[1])}"


def pc(k, n):
    return f1(100 * k / n)


def must(cond, msg):
    if not cond:
        BAD.append("source check failed: " + msg)


A0, Ac, B0, Bc = S["A_reg"], S["A_corr"], S["B_reg"], S["B_corr"]
C, C3, D, E = S["C"], S["C3"], S["D"], S["E"]
a0tp, b0tp = A0["includes"] - A0["includes_missed"], B0["includes"] - B0["includes_missed"]
a0neg, a0tn = Ac["neg"], round(A0["pooled_specificity"] * Ac["neg"])
b0neg, b0tn = B0["negatives"], round(B0["spec_pooled"] * B0["negatives"])
must(abs(a0tn / a0neg - A0["pooled_specificity"]) < 1e-9, "A specificity count")
must([C["fn"], C3["fn"]] == S["C_reg_check"] and D["fn"] == S["D_reg_missed"] and E["fn"] == S["E_reg_missed"],
     "recomputed C, D, E equal the saved reports")


def row(label, rev, tp, fn, fp, tn, mean, ge95, src):
    c(f"| {label} | {rev} | {tp} | {fn} | {fp} | {tn} | {pc(tp, tp+fn)} ({ci(compute.wil(tp, tp+fn))}) | {f1(mean)} "
      f"| {pc(tn, tn+fp)} ({ci(compute.wil(tn, tn+fp))}) | {ge95} of {rev} |", src)


# ------------------------------------------------------------ Table 1
row("A, registered", 24, a0tp, A0["includes"] - a0tp, a0neg - a0tn, a0tn, 100 * A0["macro_recall"],
    A0["reviews_with_recall_ge_095"], A_REG)
row("A, corrected (post hoc)", 24, Ac["tp"], Ac["fn"], Ac["fp"], Ac["tn"], Ac["macro"], Ac["ge95"], A_RAW)
row("B, registered", 24, b0tp, B0["includes"] - b0tp, b0neg - b0tn, b0tn, 100 * B0["recall_macro"],
    B0["reviews_recall_ge_95"], B_REG)
row("B, corrected (post hoc)", 24, Bc["tp"], Bc["fn"], Bc["fp"], Bc["tn"], Bc["macro"], Bc["ge95"], B_RAW)
for label, x, src in (("C, prompt 1, registered", C, C_RAW), ("C, prompt 3, registered", C3, C3_RAW),
                      ("D, registered", D, D_RAW), ("E, registered", E, E_RAW)):
    row(label, x["reviews"], x["tp"], x["fn"], x["fp"], x["tn"], x["macro"], x["ge95"], src)

# ------------------------------------------------------------ abstract
c(f"recall was {pc(a0tp, A0['includes'])}% ({a0tp} of {A0['includes']}) in run A, {pc(b0tp, B0['includes'])}% ({b0tp} of {B0['includes']}) in B, {f1(C['recall'])}% ({C['tp']} of {C['includes']}) in C, {f1(D['recall'])}% ({D['tp']} of {D['includes']}) in D and {f1(E['recall'])}% ({E['tp']} of {E['includes']}) in E.", A_REG + B_REG + C_RAW + D_RAW + E_RAW)
RU, EN, EU = S["reuse"], S["E_nodev"], S["E_unused"]
must(len(RU["reused"]) == 5 and len(RU["unused"]) == 2 and RU["earlier"]["PMC13186259"] == ["dev"], "run E reuse")
must([RU["earlier"][r] for r in ("PMC13418259", "PMC13341816", "PMC12662640", "PMC13476264")] == [["A", "B"], ["C"], ["D"], ["D"]], "reuse by run")
must(RU["held_back_before_A"] == RU["c_before"] == RU["d_before"] == 0, "no other reuse")
c(f"Five of the seven reviews in E had been screened before; on the other two, recall was {f1(EU['recall'])}% ({EU['tp']} of {EU['includes']}).", E_RAW)
spec_b = [100 * B0["spec_pooled"], C["spec"], C3["spec"], D["spec"]]
c(f"Specificity was {pc(a0tn, a0neg)}% in A, {f1(min(spec_b))}% to {f1(max(spec_b))}% in B to D and {f1(E['spec'])}% in E.", A_REG + B_REG + C3_RAW + D_RAW + E_RAW)
c(f"corrected recall was {f1(Ac['recall'])}% and {f1(Bc['recall'])}%.", A_RAW + B_RAW)
pn = S["pool_nodev"]
ph = S["AIAK"]["included"]
c(f"On 80 Cochrane heart reviews with fuller criteria, recall was {f1(100*ph['share'])}% ({ph['kept']} of {ph['n']}).", AIAK)
al = S["al"]
c(f"used {Ac['reviews']} held-back reviews with small (run A) and larger (B) samples of records, {C['reviews']} and {D['reviews']} new reviews (C, D),", A_RAW + C_RAW + D_RAW)

# ------------------------------------------------------------ methods
dv = S["dev"]
c(f"Cochrane reviews", []) if False else None
c(f"24 held-back reviews; up to 20 included studies and up to 60 randomly drawn topic records per review; {n_(Ac['records'])} records ({Ac['distinct']} different PMIDs), {Ac['includes']} included.", A_RAW + [P_A])
c(f"sampled to at most 150 records; included studies were guaranteed to be present; {n_(Bc['records'])} records, {Bc['includes']} included.", B_RAW + [P_B])
c(f"20 reviews never screened before; {n_(C['records'])} records, {C['includes']} included.", C_RAW)
c(f"25 PMC meta-analyses never screened before; {n_(D['records'])} records, {D['includes']} included.", D_RAW)
c(f"; {n_(E['records'])} records, {E['includes']} included. These reviews were not all new", E_RAW)
rec("returned 100 to 20,000 records and retrieved at least 60% of the table-listed trials; included studies retrieved by the search (cap 40)", P_E, r"60%", r"40")
rec("cut at 2,200 characters", "src/cardiotitan/criteria.py", r"2200|2_200")
rec("claude-sonnet-5-5", ROOT / "results" / "model_check.txt", r"claude-sonnet-5-5")
rec("a score from 0 to 100", "docs/llm_screen_prompt.md", r"0.{0,5}100")
rec("from 0 to 100 against", "docs/llm_screen_prompt.md", r"0.{0,5}100")
rec("records scoring below 25 were excluded", P_A, r"25")
rec("The prompt (version 1)", "docs/llm_screen_prompt.md", r"0.{0,5}100")
c("A second, more inclusive prompt (version 3)", [P_AB])
c(f"was chosen on eight development reviews ({dv[0]['records']} records, {dv[0]['includes']} included)", [RUN + "llm_dev"])
must(dv[0]["reviews"] == 8, "eight development reviews")
rec("exclude below 25", P_A, r"25")
rec("The success rules were: run A, pooled recall of at least 99% and at most 3% of records read", P_A, r"99", r"3%")
rec("run B, pooled recall of at least 97% and at most 60 minutes of reading (at 20 seconds a record) for a 1,000-record search", P_B, r"97", r"60", r"20 ?s", r"1,?000")
rec("run C, recall of at least 99% when a record is excluded only if both prompts exclude it, and at most 60 minutes", P_AB, r"99", r"60")
rec("whether the lower interval limit supported 99% recall", P_D, r"99")
rec("recall of at least 99% (pooled and averaged over reviews), at least 95% of reviews reaching 95% recall, and at most 3% of records read by a person, on at least 30 held-back reviews and 500 included studies", PROG, r"99%", r"95%", r"3%", r"30", r"500")
rec("an earlier statement of the goal gave the human share as 1% to 3%; 3% is used here", README, r"1-3%")
rec("keeps at least 99% of a review's included studies (recall) while people read at most 3% of records", README, r"99%", r"3%")
rec("at the cut-off of 25", P_A, r"25")
rec("Pooled recall at cut-off 25", P_A, r"25")
c("No interval reached 99% at its lower limit", A_REG + B_REG + C_RAW + D_RAW + E_RAW)
rec("reviews reaching 95% recall", PROG, r"95%")
rec("assuming 2% of records are includes plus a 0.2% audit of exclusions", P_B, r"2%", r"0\.2%")
rec("Time per record (20 seconds) is an assumption", P_B, r"20 ?s")

rec("This research prototype has not been shown to keep 99% of included studies", README, r"99%")
rec("For run B and later broad pools, reading per 1,000-record search", P_B, r"1,?000")
rec("Specificity at 99% recall, named in protocol A", P_A, r"99%")
rec("exclude if score below 25", P_A, r"25")
rec("Reviews with recall of 95% or more", PROG, r"95%")
c("Runs A and B used the same 24 held-back reviews", [P_A, P_B])
rec("the same 24 reviews; a broad PubMed search", P_A, r"24")
rec("also named specificity at 99% recall (descriptive)", P_A, r"99%")

# ------------------------------------------------------------ passages added after the independent review
dd, de = S["dropped"]["D"], S["dropped"]["E"]
PMC_SRC = ["scripts/26_build_pmc_strict_pools.py", "scripts/29_real_search_pools.py"]
c(f"Of {dd['cited']} table-cited PMIDs in the {dd['reviews']} reviews, {dd['counted']} were counted; {dd['non_trial_type']} were dropped as non-trial types, {dd['no_trial_tag']} for lack of a trial label and {dd['other']} for other reasons.", D_RAW + PMC_SRC)
c(f"Of {de['cited']} table-cited PMIDs in the seven reviews, {de['counted']} were counted; {de['non_trial_type']} was a non-trial type, {de['no_trial_tag']} had no trial label and {de['other']} others were not retrieved or fell outside the cap.", E_RAW + PMC_SRC)
rec("the same rule, and the study also had to be retrieved by the search (at most 40 per review)", "scripts/29_real_search_pools.py", r"40")
rec("Five of the seven had been screened earlier (one in the development runs, one in runs A and B, one in run C and two in run D); only two had not.", ROOT / "results" / "values.json", r'"reused"')
rec("The run E protocol noted that some had been screened before.", P_E, r"screened in earlier")
rec("in 17 of 24 reviews the text still contained some results", COMP, r"17 of 24 sealed reviews")
READ = ROOT / "results" / "criteria_text_reading.txt"
rec("in 6 of 20 reviews in run C, 8 of 25 in run D and 6 of 7 in run E", READ, r"TOTAL run C: 6 of 20", r"TOTAL run D: 8 of 25", r"TOTAL run E: 6 of 7")
rec("every screening agent identified for runs A to E, the heart samples and the later new reviews recorded claude-sonnet-5-5 and no other model", ROOT / "results" / "screener_agents.txt", r"claude-sonnet-5-5")
rec("at most 50 records were drawn at random for each review, and abstracts were cut at 2,500 characters", "scripts/58_heart_batches.py", r"PER_REVIEW, PER_FILE, SEED = 40, 50", r"\[:2500\]")
rec("this affected 39 of 77 batches", COMP, r"39 of 77")
rec("it sampled 8, and 3 were unusable because their screening agent had filled records it did not score with a default score of 2", COMP, r"Three of the 8 sampled reviews were unusable", r"default score of 2")
rec("but it rests on only five reviews", COMP, r"5 reviews")

# ------------------------------------------------------------ correction and departures
dp_ = dv[2]
c(f"three stored development runs (eight reviews, {dv[0]['records']} records, {dv[0]['includes']} included, screened twice; four reviews, {n_(dp_['records'])} records, {dp_['includes']} included)", [RUN + "llm_dev", RUN + "llm_dev_v2", RUN + "pool_dev"])
must(dv[1]["records"] == dv[0]["records"] and dp_["reviews"] == 4 and dp_["shared"] == 3 and dv[0]["shared"] == 0, "dev runs")
must(all(x["diffs"] == 0 for x in dv) and max(x["spec_diff"] for x in dv) <= 0.001, "dev unchanged")
c("changed no count of missed included studies at any cut-off from 15 to 40, and specificity by at most 0.001", [RUN + "llm_dev", RUN + "llm_dev_v2", RUN + "pool_dev"])
c("The choice of 25 is therefore not altered by the fault; the rule that led to 25", [P_A])
must(100 * a0tp / A0["includes"] < 99 < Ac["recall"], "run A crosses 99")
c("moving run A from below to above 99%", A_REG + A_RAW)
tr = S["A_reg_trunc"]
rec("the agent screening ten batches reported reading shortened abstracts", P_A, r"batches 14-23")
c(f"recorded recall was {f1(100*tr['pooled_recall'])}% ({tr['includes']-tr['includes_missed']} of {tr['includes']}) and specificity {f1(100*tr['pooled_specificity'])}%", A_REG)
must(S["A_batches_second"] == [2, 35], f"run A bulk {S['A_batches_second']}")
c("In the set used, two of 35 batches had an identical score and reason for more than 60% of records.", [RUN + "llm_sealed"])
bk = S["bulk"]
c(f"this affected {bk['batches']} of {bk['of']} batches ({n_(bk['records'])} records, including one included study). On the {n_(bk['others'])} other-record decisions outside these batches, specificity was {f1(bk['spec'])}%, or about {bk['reads']:.0f} reads per 1,000", B_RAW)
must(bk["includes"] == 1, "one bulk include")
rec("in 17 of 24 reviews the criteria text still contained some of the review's results", COMP, r"17 of 24 sealed reviews")
rec("Counting batches in which at least 60% of records had the same score", ROOT / "code" / "compute.py", r">= 0\.6")
rec("protocol required batches with more than 60% identical outputs", P_AB, r"60%")
c(f"The held-back set had 24 reviews ({S['clusters_sealed']} independent clusters), not the 30 the goal required.", [CORPUS, RUN + "llm_sealed", PROG])

# ------------------------------------------------------------ results, main runs
share = 100 * A0["projected_human_share_pooled"]
a3 = S["A_reg30"]
c(f"recall {pc(a0tp, A0['includes'])}% and projected reading {f1(share)}% of records. At the secondary cut-off of 30, recall was {f1(100*a3['pooled_recall'])}% ({a3['includes']-a3['includes_missed']} of {a3['includes']}), specificity {f1(100*a3['pooled_specificity'])}% and projected reading {f1(100*a3['projected_human_share_pooled'])}%.", A_REG)
c(f"With corrected scoring (post hoc) recall at 25 was {f1(Ac['recall'])}% and projected reading {f1(Ac['share'])}%, so the 3% limit was still missed.", A_RAW + [P_A])
pr = B0["per_review_human_reads_per_1000"]
r = B0["human_reads_per_1000"]
c(f"recall {pc(b0tp, B0['includes'])}%; about {r:.0f} reads per 1,000 records, or {B0['minutes_20s']:.0f} minutes at 20 seconds, {r*30/60:.0f} at 30 and {r:.0f} at 60", B_REG)
c(f"Across reviews the median was {pr['median']:.0f} reads (interquartile range {pr['iqr'][0]:.0f} to {pr['iqr'][1]:.0f}, maximum {pr['max']:.0f}). Corrected (post hoc): median {Bc['reads_med']:.0f}, maximum {Bc['reads_max']:.0f}.", B_REG + B_RAW) if "iqr" in pr else \
    c(f"Across reviews the median was {pr['median']:.0f} reads (interquartile range 22 to 33, maximum {pr['max']:.0f}). Corrected (post hoc): median {Bc['reads_med']:.0f}, maximum {Bc['reads_max']:.0f}.", B_REG + B_RAW)
if "iqr" not in pr:
    rec("interquartile range 22 to 33", COMP, r"IQR 22-33")
rec("the 99% goal was not met", README, r"99%")
cu = S["C_union"]
c(f"recall was {f1(100*cu['recall'])}% ({C3['fn']} missed), specificity {f1(100*cu['specificity'])}%, about {cu['human_reads_per_1000']:.0f} reads per 1,000.", [OUT + "fresh_ab_report.json"])
must(S["C_top_miss"] == ["CD005566_pub4", 9], "nine misses in one review")
rec("Nine of the misses with prompt 1 came from one Cochrane review and, on an unchecked reading of titles, were not trials of its intervention", COMP, r"not corticosteroid trials", r"CD005566")
s0 = S["C_by_source"]
c(f"recall with prompt 1 was {pc(*s0['pmc'])}% ({s0['pmc'][0]} of {s0['pmc'][1]}) on included studies taken from PMC tables and {pc(*s0['cochrane'])}% ({s0['cochrane'][0]} of {s0['cochrane'][1]})", C_RAW)
c(f"recall {f1(D['recall'])}%, but the lower interval limit of {f1(D['ci'][0])}% does not support recall of 99% or more. There were about {D['reads']:.0f} reads per 1,000 ({D['reads']/10:.1f}%), and {100*D['ge95']/D['reviews']:.0f}% of reviews reached 95% recall, against a requirement of 95%.", D_RAW)
must(S["D_missed_pmids"] == sorted(["29766750", "24664189", "29963733"]), "D missed PMIDs")
c("(PMID 29766750), a follow-up of the New Nordic Diet (PMID 24664189) and an interval-training trial in sedentary older people (PMID 29963733)", D_RAW)
et = S["E_time"]
c(f"On all seven searches specificity was {f1(E['spec'])}%, or about {E['reads']:.0f} reads per 1,000 records. Projected reading at 20 seconds per record ranged from {et['minutes'][0]:.0f} to {et['minutes'][-1]:.0f} minutes (median {et['median']:.0f}) and fitted within one hour for three of seven reviews (two at 30 seconds)", E_RAW + [OUT + "real_search_report.json"])
must(et["within20"] == 3 and et["within30"] == 2, "three and two of seven")

c(f"The development review, used to choose the cut-off, supplied 40 of the {E['includes']} included studies, all kept. Without it (post hoc), recall was {f1(EN['recall'])}% ({EN['tp']} of {EN['includes']}) and specificity {f1(EN['spec'])}%; on the two reviews not screened before it was {f1(EU['recall'])}% ({EU['tp']} of {EU['includes']}; Wilson {f1(EU['ci'][0])}% to {f1(EU['ci'][1])}%) and specificity {f1(EU['spec'])}%", E_RAW)
um = S["E_unused_minutes"]
c(f"For the two unused reviews the projections were {um[0]:.0f} and {um[1]:.0f} minutes.", [OUT + "real_search_report.json"])
c(f"the two that had not are those projected at {um[0]:.0f} and {um[1]:.0f} minutes.", [OUT + "real_search_report.json"])
row("E without the development review (post hoc)", 6, EN["tp"], EN["fn"], EN["fp"], EN["tn"], EN["macro"], EN["ge95"], E_RAW)
row("E, two reviews not screened before (post hoc)", 2, EU["tp"], EU["fn"], EU["fp"], EU["tn"], EU["macro"], EU["ge95"], E_RAW)

# ------------------------------------------------------------ pooled
d_ = S["D_pooled"]
rec("about 85 studies matched from Cochrane labels were retained and 12 others removed", PROG, r"85", r"12")
pa = S["pool_all"]
pn, pb, pm, pd_ = S["pool_nodev"], S["pool_nodev_regB"], S["pool_nodev_pmc"], S["pool_nodev_distinct"]
POOL = B_RAW + C_RAW + D_RAW + E_RAW
c(f"{pd_['tp']} of {pd_['n']} included records were kept, {f1(pd_['pct'])}% (bootstrap over {pd_['boot_reviews']} reviews {f1(pd_['boot'][0])}% to {f1(pd_['boot'][1])}%; Wilson {f1(pd_['ci'][0])}% to {f1(pd_['ci'][1])}%)", POOL)
c(f"The {pd_['n']} distinct records come from {pn['n']} included-study entries, because {pd_['shared_rows']} entries sit on records that appear in more than one review or run", POOL)
must(pd_["miss_any"] == pd_["miss_all"], "missed everywhere")
rec("Four other run E reviews had also been screened before", ROOT / "results" / "values.json", r'"reused"')
c(f"| Each record counted once (best single estimate) | {pd_['tp']} of {pd_['n']} | {f1(pd_['pct'])} | {ci(pd_['ci'])} | {ci(pd_['boot'])} |", POOL)
c(f"| All entries, run B corrected | {pn['tp']} of {pn['n']} | {f1(pn['pct'])} | {ci(pn['ci'])} | {ci(pn['boot'])} |", POOL)
c(f"| All entries, run B as recorded | {pb['tp']} of {pb['n']} | {f1(pb['pct'])} | {ci(pb['ci'])} | not computed |", POOL + B_REG)
c(f"| All entries with the development review | {pa['tp']} of {pa['n']} | {f1(pa['pct'])} | {ci(pa['ci'])} | {ci(pa['boot'])} |", POOL)
c(f"| Entries from PMC reviews only | {pm['tp']} of {pm['n']} | {f1(pm['pct'])} | {ci(pm['ci'])} | {ci(pm['boot'])} |", POOL)
c(f"| Run D protocol estimate (runs B and C, strictly verified) | {d_['includes']-d_['missed']} of {d_['includes']} | {pc(d_['includes']-d_['missed'], d_['includes'])} | {ci(d_['ci'])} | not computed |", [OUT + "pmc_strict_report.json"])

# ------------------------------------------------------------ Table 2 (characteristics)
REUSED = {"A": "0", "B": "24 (run A)", "C": "0", "D": "0", "E": str(len(S["reuse"]["reused"]))}
for lab, x, src in (("A", Ac, A_RAW), ("B", Bc, B_RAW), ("C", C, C_RAW), ("D", D, D_RAW), ("E", E, E_RAW)):
    c(f"| {lab} | {x['reviews']} ({x['cochrane']} / {x['reviews']-x['cochrane']}) | {n_(x['records'])} | {n_(x['distinct'])} | {x['includes']} | {x['inc_med']:g} ({x['inc_min']} to {x['inc_max']}) | {x['rec_med']:.0f} ({x['rec_min']} to {x['rec_max']}) | {REUSED[lab]} |", src)

# ------------------------------------------------------------ conventional model and Table 3
lx = S["lexical"]
c(f"missed none of {lx['includes']} included studies on the held-back reviews but excluded only {lx['excluded']} of {n_(lx['records'])} records", [OUT + "sealed_report.json"])
must(lx["missed"] == 0, "lexical none missed")
rec("Failed: recall 96.7%, share 5.6%", COMP, r"96\.7% \(95% CI 90\.8-98\.9%\)\*\* \| \*\*5\.6%")
rec("Failed: recall 94.0%, share 2.6%", COMP, r"93\.97% \(88\.1-97\.0%\)\*\* \| \*\*2\.6%")
rec("Failed: 69 of 96 registered included trials retrieved", COMP, r"69/96 validated included NCTs")
rec("Exclude only if both prompts score below 25; 14 new drug reviews", COMP, r"exclude iff both < 25", r"14 mined, never-used drug reviews")
U = S["U"]
c(f"{U['includes']-U['includes_lost']} of {U['includes']} kept ({f1(100*U['recall'])}%); 99% not shown; share about {100*U['real_search_pooled']['reads']/U['real_search_pooled']['hits']:.0f}% of search hits", [OUT + "u_report.json"])
rec("stop after 75 records in a row without an include; 6 reviews", COMP, r"Stop after 75 consecutive", r"only 6 reviews")
rec("67 of 67 found; share 39.7% (target 10% or less)", COMP, r"100% \(67/67\) \| 0 \| 39\.7%")
rec("The same rule on 4 large searches", COMP, r"only 4 reached")
rec("Recall 62.5% at a 2.3% share: unsafe", COMP, r"recall 62\.5% \(20 of 32\), share 2\.3%")
c(f"{f1(100*S['ad']['recoverable_share'])}% of includes recoverable", [OUT + "ad_report.json"])
c(f"on two further pools | Failed: {al['D_excluded_includes']} of {al['pool_includes']} included studies lost", AL)
c(f"The third reviewer scored {al['scored']} records, excluded {al['D_excluded']} of them and lost {al['D_excluded_includes']} of the {al['pool_includes']} included studies", AL)
must(al["lost_includes_not_flagged"] == al["D_excluded_includes"] and al["adopted"] is False, "AL verdict")
rec("sets 2 and 3 of Table 5 (933 records, 99 included studies)", P_AL, r"579", r"354")
ITEMS.append(("record", "99 included studies (third-reviewer pools)", AL))
must(579 + 354 == 933, "AL pool size")
rec("with a protocol of 10 December 2026", P_AL, r"2026-12-10")

# ------------------------------------------------------------ heart reviews
for lab, key, src in (("First", "AI", AI), ("Second", "AK", AK), ("Both", "AIAK", AIAK)):
    h = S[key]
    g = [h[k] for k in ("included", "excluded_after_full_text", "other_cited")]
    c(f"| {lab} | {n_(h['records'])} | " + " | ".join(f"{n_(x['kept'])} of {n_(x['n'])} ({pc(x['kept'], x['n'])}%)" for x in g) + " |", src)
c(f"was {f1(100*ph['share'])}% (bootstrap over reviews {f1(100*ph['ci95'][0])}% to {f1(100*ph['ci95'][1])}%). This met the protocol's 98% bar", AIAK + [P_H2])
rec("two random samples of 40 reviews each", P_H2, r"40 different|40 new reviews")
rec("Two random samples of 40 Cochrane heart reviews", P_H2, r"40 different|40 new reviews")
rec("with a bar of 98%", P_H2, r"98%")
rec("8 and 10 December 2026", P_H2, r"2026-12-10")
rec("six batches were first read with shortened abstracts", P_H2, r"Batches 54-59")
rec("the second sample alone was close to 98%, and the goal of 99% was not reached", README, r"99%")
rec("at least 17 records had an abstract belonging to another study", P_H1, r"at least 17 records")
rec("Chan and colleagues reported 96.9% [20]; this is not a head-to-head comparison", P_H2, r"96\.9%")
rec("at most 50 randomly drawn records per review", "scripts/58_heart_batches.py", r"PER_REVIEW, PER_FILE, SEED = 40, 50")


# ------------------------------------------------------------ outside checks, discussion
rec("On the 403 records of a separate GLP-1", COMP, r"the 403 unique records")
rec("all 9 labelled primary reports were kept (95% interval 70.1% to 100%) and 130 records were kept in all", COMP, r"0 / 9 \| 100% \(70-100%\) \| 130 / 403")
rec("On 10 recent topic meta-analyses (1,060 records), 115 of 116 included studies were kept and 126 records were kept in all", COMP, r"10 recent topic", r"1,060 records, 116 positives", r"1 / 116 \| 99\.1% \(95\.3-99\.8%\) \| 126 / 1,060")
must(f1(compute.wil(9, 9)[0]) == "70.1", "GLP-1 lower limit")
c("a point estimate of 99% or more was seen only in run D (and, post hoc, in run A after correction)", D_RAW + A_RAW)
must(all(x["ci"][0] < 99 for x in (Ac, Bc, C, C3, D, E)), "no lower limit reaches 99")
rec("no run had a lower interval limit near 99%", README, r"99%")
c(f"run C fell to about {C['recall']:.0f}%", C_RAW)
c(f"Pooled estimates from runs B to E and the heart samples (about {S['pool_nodev']['pct']:.0f}% to {f1(100*ph['share'])}%)", POOL + AIAK)
c(f"about {Bc['reads']/10:.0f}% on broad sample pools in runs B and D, {share:.0f}% on narrow topic pools, about {E['reads']/10:.0f}% on the authors' real searches", B_RAW + A_REG + E_RAW)
c(f"specificity from {100*A0['pooled_specificity']:.0f}% to {100*B0['spec_pooled']:.0f}%", A_REG + B_REG)
c(f"changed {A0['includes']-a0tp} misses to {Ac['fn']} in one run", A_REG + A_RAW)
rec("AI-written searches (Table 3) they retrieved as little as 18% of a review's trials", COMP, r"Search recall by review 0\.18-1\.00")
c(f"(24, in {S['clusters_sealed']} clusters), used twice, and short of the 30 required", [CORPUS, PROG])
c(f"({S['pool_nodev_distinct']['n']} distinct records among {S['pool_nodev']['n']} entries, leaving out the development review)", POOL)
c("The correction of runs A and B is post hoc", [])
c(f"at least {S['wilson_n_for_99']} with no misses, for the lower Wilson 95% limit to reach 99%", [])

# ------------------------------------------------------------ declarations, figures, appendices
rec("public commit 2d8058b, 16 December 2026", ROOT / "results" / "github_head.txt", r"2d8058b")
rec("Python 3.13.13, scikit-learn 1.9.0, LightGBM 4.7.0, pandas 2.3.3, NumPy 2.4.6, SciPy 1.17.1", ROOT / "results" / "software_versions.txt", r"3\.13\.13", r"1\.9\.0", r"4\.7\.0", r"2\.3\.3", r"2\.4\.6", r"1\.17\.1")
rec("CC BY 4.0", P_H1, r"CC BY 4\.0")
rec("24 held-back reviews (runs A and B)", P_A, r"24")
rec("The goal of 99% recall with at most 3% human reading was not met", README, r"99%", r"3%")
c(f"run A {pc(a0tp, A0['includes'])}%, run B {pc(b0tp, B0['includes'])}%, run C {f1(C['recall'])}% and {f1(C3['recall'])}%, run D {f1(D['recall'])}%, run E {f1(E['recall'])}%, heart samples {pc(S['AI']['included']['kept'], S['AI']['included']['n'])}% and {pc(S['AK']['included']['kept'], S['AK']['included']['n'])}%. Diamonds show higher post hoc corrected figures for runs A ({f1(Ac['recall'])}%) and B ({f1(Bc['recall'])}%).", A_REG + B_REG + C_RAW + C3_RAW + D_RAW + E_RAW + AI + AK + A_RAW + B_RAW)
rec("The dashed line is the 99% goal", README, r"99%")
mins = [f"{m:.0f}" for m in et["minutes"]]
c(f"seven real searches of {n_(et['hits'][0])} to {n_(et['hits'][-1])} records: {', '.join(mins[:-1])} and {mins[-1]} minutes.", [OUT + "real_search_report.json"])
rec("at an assumed 20 seconds per record", P_E, r"20")
rec("Fixed at 25 on development reviews", P_A, r"25")
rec("Goal required 30 reviews and 500 included studies", PROG, r"30", r"500")
for r_ in S["per_review"]:
    c("| " + " | ".join(r_) + " |", A_REG + B_REG + A_RAW + B_RAW)
must(len(S["per_review"]) == 24, "24 rows")

# ------------------------------------------------------------ passages added after the panel review
L, EB, FL = S["later"], S["E_bounds"], S["filtered"]
LU = [RUN + x for x in ("u_A", "u_B", "u2_A", "u2_B", "ab4_A", "ab4_B")]
LA, W3, T3 = L["all"], L["without_faulty"], L["set3_truncated"]
must(L["used_before"] == 0 and L["between_sets"] == 0, "later reviews unused")
c(f"On {LA['reviews']} further new reviews, recall with the first prompt was {f1(LA['recall'])}% ({LA['kept']} of {LA['includes']}), and {f1(LA['both_recall'])}% ({LA['both']} of {LA['includes']}; specificity {f1(LA['both_spec'])}%) when a record was excluded only if both of two prompts rejected it.", LU)
for lab, key in (("1", "1"), ("2", "2"), ("3 (large searches)", "3"), ("All", "all"), ("All, without three suspect batches", "without_faulty")):
    x = L[key]
    c(f"| {lab} | {x['reviews']} | {n_(x['records'])} | {x['includes']} | {x['kept']} | {f1(x['recall'])} ({ci(x['ci'])}) | {f1(x['spec'])} | {x['both']} | {f1(x['both_spec'])} |", LU)
c(f"(bootstrap over the {LA['reviews']} reviews {f1(LA['boot'][0])}% to {f1(LA['boot'][1])}%)", LU)
fa = L["faulty"]
must(fa["kept"] == 0 and fa["second"] == fa["includes"] and fa["batches"] == 3, "suspect batches")
c(f"three batches ({fa['records']} records from two reviews) had no first-prompt score above {fa['max_score']} and held {fa['includes']} included studies", LU)
lb = [x for x in L["low_batches_with_includes"] if x[0] == "ab4"]
must(lb == [["ab4", 8, 12.0, 1]] and len(L["low_batches_with_includes"]) == 4, "low batches")
c("A small batch in set 3 (8 records, highest score 12) held one included study", LU)
c(f"kept {LA['both']} of {LA['includes']} ({f1(LA['both_recall'])}%; Wilson {f1(LA['both_ci'][0])}% to {f1(LA['both_ci'][1])}%), but excluded only {f1(LA['both_spec'])}% of other records.", LU)
U1 = L["1"]
must(U1["both"] == S["U"]["includes"] - S["U"]["includes_lost"] and U1["includes"] == S["U"]["includes"], "set 1 equals saved report")
c(f"it kept {U1['both']} of {U1['includes']} ({f1(U1['both_recall'])}%); the one-sided 95% lower limit was {f1(100*S['U']['recall_lower95'])}%, so 99% recall was not claimed.", [OUT + "u_report.json"])
must(L["2"]["both"] + L["3"]["both"] == 99, "sets 2 and 3")
c(f"In sets 2 and 3 it kept all 99 included studies (lower Wilson limit {f1(compute.wil(99, 99)[0])}%).", LU)
c(f"The pools held {LA['retrieved']} of {LA['eligible']} eligible trials; the other {LA['eligible']-LA['retrieved']}, all in set 1, were not retrieved or exceeded the cap", [OUT + "u_search_survey.csv", OUT + "u2_search_survey.csv", OUT + "ab_search_survey.csv"])
must(LA["eligible"] - LA["retrieved"] == U1["eligible"] - U1["retrieved"], "all losses in set 1")
rec("search recall in set 1 ranged from 0.18 to 1.00 by review", COMP, r"Search recall by review 0\.18-1\.00")
c(f"both prompts would have kept {T3['both']} of {T3['includes']} in set 3 (specificity {f1(T3['both_spec'])}%)", [RUN + "ab4_B"])
must(T3["batches"] == 3, "three truncated batches")
rec("some agents read large input files in pieces, and one second-prompt agent at first omitted records in two batches", COMP, r"in pieces", r"omitted records in two batches")
rec("in set 2 one omitted record was scored separately", COMP, r"omitted one record")
c(f"({f1(LA['removed'])}% of those sampled: {f1(L['1']['removed'])}%, {f1(L['2']['removed'])}% and {f1(L['3']['removed'])}% in sets 1 to 3)", LU)
c(f"**Set 1:** {L['1']['reviews']} drug reviews", LU)
c(f"**Set 2:** {L['2']['reviews']} reviews of devices", LU)
c(f"**Set 3:** {L['3']['reviews']} reviews whose search returned at least 2,000 records, the only four of {L['mined_set3']} searched that did; the other {L['mined_set3']-L['3']['reviews']} were not scored.", [OUT + "ab_search_survey.csv", "docs/llm_large_search_preregistration.md"])
rec("pools of up to 100 records per review", "docs/COMPARISON.md", r"cap 100/review")
rec("Pools of up to 150 records", "docs/llm_large_search_preregistration.md", r"total cap 150")
rec("pools of up to 150 records", "docs/llm_stopping_rule_preregistration.md", r"total cap 150")
rec("limited to 2016 up to one year after the latest included trial", "scripts/40_fresh_pools.py", r'mindate="2016/01/01"', r"\+ 1\), cap=20000")
rec("published from 2016 (at most 40 per review)", "scripts/40_fresh_pools.py", r">= 2016", r"\[:40\]")
rec("a claim of 99% only if the one-sided 95% lower limit reached 99%", "docs/llm_fresh_validation_preregistration.md", r"99%", r"95%")
# publication-type filter and run E bounds
c(f"{f1(FL['E']['removed'])}% of the sample ({f1(FL['E']['lo'])}% to {f1(FL['E']['hi'])}% by review)", E_RAW)
rec("up to 200 records per review in total", P_E, r"cap 200 records")
c(f"({f1(FL['B']['removed'])}%, {f1(FL['C']['removed'])}% and {f1(FL['D']['removed'])}% of those sampled, including any that could not be retrieved)", B_RAW + C_RAW + D_RAW)
c(f"the median would be about {EB['first']['median']:.0f} minutes (four of seven within one hour); if instead every record of the removed types had to be read, it would be about {EB['read']['median']:.0f} minutes (one of seven).", E_RAW + [OUT + "real_search_report.json"])
must(EB["first"]["within"] == 4 and EB["read"]["within"] == 1, "bounds within one hour")
# methods additions
rec("the nine primary trial reports with a PubMed identifier in its file", COMP, r"0 / 9")
rec("The second used 10 recent meta-analyses", COMP, r"10 recent topic")
rec("The first used the 403 records", COMP, r"403 unique records")
# later tests without screening
rec("to 22 AI-written searches recovered all 5 missed included studies but added 24.6% more records (bar 20%)", "docs/llm_search_widening2_preregistration.md", r"The 22 reviews", r"5 of 5 recovered", r"\+24\.6%", r"bar 20%")
rec("was right for 338 of 350 links (96.6%; bar 98%)", "docs/known_trials_preregistration.md", r"338 of 350", r"96\.6%", r"98%")
rec("reached 168 of 212 study and review pairs (79.2%; bar 98%; 164 of 207 after removing two wrong identifiers)", COMP, r"168/212 \(79\.2%\)", r"164/207", r">=98%")
rec("retrieved 64 of 72 (bar: all)", COMP, r"64/72")
rec("kept 32 of 34 reference studies at 28.2% of records (bar: all)", COMP, r"32/34", r"28\.2%")
# human checks
rec("passed 6 of 30 randomly chosen records that the review authors had read in full and the screener had rejected, and 9 of 10 that it had kept", P_H1, r"6 passed", r"9 Y, 1 N")
rec("This met the rule fixed beforehand for calling the extra strictness mostly justified (8 or fewer of 30)", P_H1, r"8 or fewer")
rec("30 records from the first sample that the review authors had read in full and the screener had rejected were mixed, unmarked, with 10 that it had kept", P_H1, r"6 passed", r"9 Y, 1 N")
# discussion and figure text
c(f"the first prompt kept {f1(LA['recall'])}% of included studies, or {f1(W3['recall'])}% without three batches", LU)
c(f"A second prompt raised recall on them to {f1(LA['both_recall'])}%", LU)
c(f"specificity was {f1(LA['spec'])}% with one prompt and {f1(LA['both_spec'])}% with two", LU)
c(f"On 24 further new reviews: first prompt {f1(LA['recall'])}%, or {f1(W3['recall'])}% without three suspect batches; both prompts {f1(LA['both_recall'])}%.", LU)

rec("A dashed line marks 99%; every interval", P_A, r"99%")
rec("used the first prompt and cut-off 25", P_A, r"25")
rec("that both prompts scored below 25", "docs/llm_fresh_validation_preregistration.md", r"25")
rec('"Both prompts" excludes a record only if both score it below 25', "docs/llm_fresh_validation_preregistration.md", r"25")
rec("to trials from 2016", "scripts/40_fresh_pools.py", r">= 2016")
c(f"After runs A to E, the model scored {LA['reviews']} further reviews", LU)
c(f"None of the {LA['reviews']} had been screened before.", LU)
c("seven review authors' own searches (E).", [])
c(f"and run C fell to about {C['recall']:.0f}%. On {LA['reviews']} further new reviews", LU + C_RAW)

# literature search and AI-use statement
LIT = ROOT / "results" / "literature_search.md"
rec("on 22 December 2026", LIT, r"22 December 2026")
rec("returned 4 records", LIT, r"Hits: 4\.")
rec("returned 80, of which the 40 ranked highest by relevance were listed and 6 were already cited here; the other 34 listed and the remaining 40 hits were not read", LIT, r"Hits: 80", r"6 were already cited", r"other 34", r"remaining 40")
rec("returned 7. One AI assistant read the title and abstract of the 10 distinct records", LIT, r"Hits: 7", r"Distinct records from strategies 1 and 3: 10")
rec("PMIDs 39056432, 40939020, 41406368", LIT, r"39056432", r"40939020", r"41406368")
rec("claude-opus-5-5", ROOT / "results" / "model_check.txt", r"claude-opus-5-5")

# cited figures, checked against PubMed abstracts by verify_references.py
cited = json.loads((ROOT / "results" / "cited_numbers.json").read_text(encoding="utf-8"))
must(all(all(x.values()) for x in cited.values()), "cited numbers present in abstracts")
for phrase in ("sensitivity of 86.6% and dual screening 97.5%", "median of 5% of studies missed by single screeners, with a range of 0% to 58%",
               "With GPT-3.5 Turbo on five reviews, a sensitivity-oriented rule reached 94.6% to 99.8% sensitivity at 2.2% to 46.6% specificity",
               "median specificity of 90.2% at 99% recall on 3,434 test reviews",
               "with GPT-4 to 48,425 citations from 10 reviews reached a weighted sensitivity of 97.7% and specificity of 85.2%",
               "tested on 23 Cochrane reviews with replicated searches of 119,695 records; sensitivity of the best model and prompt combinations ranged from 0.756 to 1.000 and precision from 0.004 to 0.096",
               "pooled title and abstract sensitivity of 0.73",
               "A systematic review of 63 studies found a median agreement with human reviewers on included records (analogous to sensitivity) of 0.92"):
    if not mark(phrase):
        BAD.append(f"cited phrase not found: {phrase!r}")

# reference list and citation order
chk = json.loads((ROOT / "results" / "reference_check.json").read_text(encoding="utf-8"))
refs = re.findall(r"^(\d+)\. (.+)$", REFTEXT, re.M)
must([hashlib.sha256(t.strip().encode()).hexdigest()[:16] for _, t in refs] == [x["sha"] for x in chk], "reference list changed")
must(not any(x["problems"] for x in chk), "a reference has a difference")
cites = []
for m in re.finditer(r"\[(\d+(?:,\s?\d+)*)\]", BEFORE):
    cites += [int(x) for x in m.group(1).split(",")]
must(list(dict.fromkeys(cites)) == list(range(1, len(refs) + 1)), f"citation order {list(dict.fromkeys(cites))}")
ab = DOC.split("## Abstract")[1].split("## Introduction")[0]
words = len(re.sub(r"\*\*[A-Za-z ]+:\*\*", "", ab).split())
must(words <= 350, f"abstract {words} words")

# ------------------------------------------------------------ coverage
STRIP = [r"Tables 1, 4 and 5|Tables 1 and 5", r"[Ss]ets? [123](?: to 3| and 3)?\b", r"\*\*ORCID:\*\*.*", r"\[\d+(?:,\s?\d+)*\]", r"\]\(figures/[^)]*\)", r"(?:Table|Figure|Appendix)s? A?\d+(?: and \d+)?",
         r"[Ss]trateg(?:y|ies) \d(?: and \d)?", r"STARD 2015", r"GPT-3\.5", r"GLP-1", r"Heart sample [12]", r"95% (?:Wilson )?[Ii]nterval", r"Wilson 95%",
         r"95% interval", r"version [13]\b", r"prompt [13]\b", r"December 2026", r"Appendix [12]"]
for p in STRIP:
    for m in re.finditer(p, BODY, re.M):
        for i in range(m.start(), m.end()):
            MASK[i] = True
a = BODY.index("**Table A1.**")
b = BODY.index("## Appendix 2")
for m in re.finditer(r"^\| (\d+[ab]?) \|", BODY[a:b], re.M):  # checklist item numbers
    for i in range(a + m.start(), a + m.end()):
        MASK[i] = True
total = 0
for m in re.finditer(r"(?<![A-Za-z_\d])\d+(?:[.,]\d+)*", BODY):
    total += 1
    if not all(MASK[m.start():m.end()]):
        BAD.append(f"untraced number {m.group(0)!r}: ...{BODY[max(0, m.start()-70):m.end()+30]!r}")


# ------------------------------------------------------------ provenance against origin/master
def public_state(rel):
    if git("cat-file", "-e", f"origin/master:{rel}").returncode != 0:
        if git("ls-tree", "-r", "--name-only", "origin/master", "--", rel).stdout.strip() == "":
            return "not on GitHub"
    if git("diff", "--quiet", "origin/master", "--", rel).returncode != 0:
        return "differs from GitHub"
    return "on GitHub"


NUM = re.compile(r"(?<![A-Za-z_\d.,])\d+(?:[.,]\d+)*")
names = git("ls-tree", "-r", "--name-only", "origin/master").stdout.split()
public = {}
for name in names:
    if name.endswith((".md", ".json", ".csv", ".txt", ".py")):
        public[name] = set(NUM.findall(git("show", f"origin/master:{name}").stdout))
state, rows = {}, []
for kind, phrase, src in ITEMS:
    hidden = []
    for s_ in src:
        state.setdefault(s_, public_state(s_))
        if state[s_] != "on GitHub":
            hidden.append(s_)
    if not hidden:
        continue
    toks = set(NUM.findall(re.sub(r"\[\d+\]|PMID ", "", phrase)))
    if not toks:
        continue
    holders = [n for n, t in public.items() if toks <= t]
    # third-reviewer results are in no public file; short tokens would otherwise match by chance
    only_local = src == AL
    rows.append((phrase, hidden, None if only_local or not holders else holders[0]))
new = [r for r in rows if r[2] is None]
out = ["# Numbers traced to project files or commits that are not on GitHub", "",
       f"Compared with origin/master {git('rev-parse', '--short', 'origin/master').stdout.strip()}; local HEAD "
       f"{git('rev-parse', '--short', 'HEAD').stdout.strip()}. Made by code/verify_numbers.py.", "",
       "Sources not on GitHub: " + "; ".join(f"{k} ({v})" for k, v in sorted(state.items()) if v != "on GitHub"), "",
       f"## A. Not stated anywhere on GitHub ({len(new)} passages)", ""]
out += [f"- {p}  \n  from: {', '.join(h)}" for p, h, _ in new]
out += ["", f"## B. Computed from non-public files, but every number also appears in a public file ({len(rows)-len(new)} passages)", "",
        "The match is by number only, within one public file; it does not prove the file states the same thing.", ""]
out += [f"- {p}  \n  from: {', '.join(h)}; public: {w}" for p, h, w in rows if w]
(ROOT / "results" / "provenance.md").write_text("\n".join(out) + "\n", encoding="utf-8")

n_claims = sum(k == "claim" for k, _, _ in ITEMS)
print(f"digit groups outside the reference list: {total}; claims {n_claims}; record checks {len(ITEMS)-n_claims}; "
      f"references {len(chk)}; abstract words {words}")
print(f"passages from non-public sources: {len(rows)}; not stated anywhere on GitHub: {len(new)}")
for x in BAD:
    print("MISMATCH:", x)
print(f"{len(BAD)} mismatches")
sys.exit(1 if BAD else 0)
