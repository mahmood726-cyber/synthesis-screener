# Pre-registration HF1: earlier meta-analyses as a guide to screening order (ivabradine in heart failure), written before any search or review is opened

Date: 2026-12-12. Source of the question: the owner's HF master protocol draft 0.2, module HF-09, and the owner's ideas (search dates and included trials of earlier meta-analyses, labels from full texts, priority to newer records, careful reading of earlier protocols). Ordering only: **no record is excluded by any rule here.** No AI scoring of records.

## Already known when writing (disclosed)
The HF-09 module names SHIFT, BEAUTIFUL, J-SHIFT, EDIFY, ETHIC-AHF, and says the 2020 Cochrane review (CD013004) has 19 RCTs (76 reports) and pooled HF and non-HF questions differently from the protocol. No query of this pilot has been run and no review's included list has been read. The earlier update-window test AD failed its coverage bar (58.2%) with reviews matched by trial overlap, often on other questions.

## Reviews
- Found by the HF-09 previous-review PubMed query, verbatim.
- Eligible: systematic review or meta-analysis of ivabradine with heart failure as an eligible population; open full text; an identifiable list of included RCTs; a stated search end date (latest search date in Methods/abstract; month only = last day of month).
- Every retrieved record gets a logged decision (eligible, or the first failed condition).
- **Target** = the eligible review with the latest search end date among those listing at least 8 RCTs with heart failure patients. **Earlier** = all other eligible reviews with an earlier search end date.

## Studies and reports
The unit is the study (trial). Reports are grouped as the reviews group them; where reviews disagree, the difference is logged. Reference set = studies in the target's included list whose population has heart failure (CAD or LV dysfunction without clinical HF is listed separately, per HF-09). Studies with no PubMed report are counted and reported, not dropped silently.

## Searches
Q-broad = HF-09 PubMed broad query, verbatim. Q-mesh = the same with the drug block extended by "Ivabradine"[Mesh] OR "ivabradine"[nm] OR ivabradine[ot]. Publication-date ceiling = the target's search end date for both, so later records cannot affect the comparison. ClinicalTrials.gov query run as written, reported descriptively.

## Ordering rule (fixed)
Cutoff = latest search end date among the earlier reviews, minus 12 months (protocol overlap rule).
Tier 1 = report of a study included in any earlier review. Tier 2 = other Q-mesh records published after the cutoff. Tier 3 = all remaining Q-mesh records (still read).

## Bars
- B1 search: Q-broad retrieves at least one report of every reference study that has a PubMed record.
- B2 coverage: at least 98% of reference studies are reached in tiers 1+2.
- B3 value: tiers 1+2 hold at most 50% of Q-mesh records.
Reported with no bar: reference studies gained by Q-mesh over Q-broad; position of the last reference study in the ordering; earlier reviews' excluded-at-full-text studies with reasons (count of usable human labels); where review criteria differ from HF-09.

## Limits fixed now
One drug and about 20 studies: passing cannot certify any recall level (598 studies with none missed would be needed for a 99.5% lower bound). Reviews copy from each other and share databases, so agreement is not independent evidence of completeness. Included lists are reference judgements of those authors, not adjudicated by us. If no eligible target or earlier review exists, that is the result; the rules are not relaxed.

## Amendment 1 (2026-12-12, before any query was run or review opened; owner: the ideas are not being tried deeply enough)
- Modules: HF-09 ivabradine, HF-07 SGLT2 inhibitors, HF-14 intravenous iron, each with its own HF-09-style queries from the protocol. Same eligibility and bars, reported per module and pooled; a module that fails is not dropped.
- Chains: every eligible review with at least one eligible review of an earlier search date is a target in turn (supersedes "one target"). Bars B2/B3 are judged on all target-review pairs: B2 pooled over unique study-target pairs, B3 as the median tier 1+2 share. B1 uses each module's latest target.
- Harvest per review: search end date per database, exact queries, registration/protocol (PROSPERO, Cochrane) and its eligibility criteria, departures from it, included studies with all reports, excluded studies with reasons, outcome tables, supplements. Every item carries the source and a verbatim quote or location; PMIDs are looked up, never recalled; not found stays blank.
- To keep the work bounded: at most 12 eligible reviews per module, taken as the Cochrane reviews plus the latest search date in each calendar year then the next latest, until 12.
- Phase 2 (not covered here, needs its own pre-registration): use the harvested criteria and human include/exclude labels to test the AI screener.

## Disclosure and amendment 2 (2026-12-12, after harvest counts for IV iron and SGLT2; before we ran any query)
- Seen: another session of the same owner (hf-living-atlas) ran HF-14 searches with no date ceiling and reported that Q-broad (1,467 records) found all 31 HF trial reports listed as included in hf1/iron/studies.csv. **B1 for IV iron is therefore not blind**; it is re-run with the date ceiling and labelled "confirmatory only, result already known". It also reported two included-labelled records not eligible for an HF IV-iron question (PMID 28510680 oral iron; 20466657 design paper, not HF); the HF-eligibility rule already excludes these.
- Change: reviews named in the protocol's prior-review register for a module are harvested in addition to the 12 (reason: the cap dropped the 2025 Nature Medicine IV-iron review, PMID 40159279). Results are reported with and without them.

## Amendment 3 (2026-12-12, after all three harvests, before we ran any primary-study query)
**Q-mesh for the other modules** (added to the module's Q-broad drug block with OR):
- SGLT2: "Sodium-Glucose Transporter 2 Inhibitors"[Mesh] OR "Sodium-Glucose Transporter 2 Inhibitors"[Pharmacological Action] OR dapagliflozin[nm] OR empagliflozin[nm] OR canagliflozin[nm] OR ertugliflozin[nm] OR sotagliflozin[nm] OR dapagliflozin[ot] OR empagliflozin[ot] OR sotagliflozin[ot]
- IV iron: "ferric carboxymaltose"[nm] OR "ferric derisomaltose"[nm] OR "Iron-Dextran Complex"[Mesh] OR "Ferric Oxide, Saccharated"[Mesh] OR "Anemia, Iron-Deficiency"[Mesh] OR "Iron Deficiencies"[Mesh] OR "intravenous iron"[ot] OR "iron deficiency"[ot] OR "ferric carboxymaltose"[ot]

**Study grouping and filtering:** reports are one study if they share a PMID or a normalised study label (lower case, brackets and punctuation removed). Non-randomised, observational, meta-analysis, pooled and cross-trial rows are dropped, using each harvest's own markings; SGLT2 keeps only rows marked sglt2_study=yes.

**HF2, tight search built from earlier reviews (owner's idea).** For each target, the training set is the PubMed reports of HF studies included in any earlier review. Tight = Q-mesh AND D, where D is an OR of design terms chosen by greedy set cover of the training reports from this fixed list: "Randomized Controlled Trial"[pt], "Controlled Clinical Trial"[pt], "Clinical Trial"[pt], randomized[tiab], randomised[tiab], randomly[tiab], random*[tiab], placebo[tiab], "double-blind"[tiab], "Double-Blind Method"[mh], trial[ti], trial[tiab]. Coverage is decided by PubMed itself; ties go to the term giving fewer hits, then list order. Nothing from the target is used to build it. Test set = the target's HF studies not included in any earlier review.
- T1: Tight retrieves every test study that Q-mesh retrieves (pooled over unique study-target pairs).
- T2: Tight holds at most 50% of Q-broad records (median over targets).
- Reported: all target studies reached by (earlier lists) + (Tight after the cutoff), and that reading load against Q-broad. A measurement only; HF1's no-exclusion rule stands.
- IV iron is **not blind** for HF2 either: the peer session reported a tight filtered search (191 records) that found all 25 randomised reports.

## Amendment 4 (2026-12-12, AFTER the first HF1/HF2 results; owner: take trials from forest plots, demographic tables and other parts of the papers)
First results (kept as the pre-registered ones): B2 168/212 (79.2%, fail); B3 median 26.6% (pass); T1 64/72 (fail); T2 median 23.9% (pass).
Second pass, post hoc and labelled as such: for the same 36 reviews, read every forest plot, characteristics/demographic table, outcome table, flow diagram and supplement figure; list each study as printed with its reference number and PubMed number from the review's reference list. Studies added this way are reported separately. Rules, queries and bars are unchanged.

## HF3 (pre-registered 2026-12-12, before any ARNI review is opened or ARNI query run by us): one frozen design filter on an untouched module
**Filter F, frozen:** the union of every term HF2's greedy cover chose on the three modules: "Randomized Controlled Trial"[pt] OR "Clinical Trial"[pt] OR random*[tiab] OR placebo[tiab] OR trial[ti]. Not adjusted again.
**Module:** HF-04 ARNI, with the protocol's Q-broad verbatim. Q-mesh adds: sacubitril[nm] OR "sacubitril and valsartan sodium hydrate drug combination"[nm] OR "Neprilysin/antagonists and inhibitors"[Mesh] OR sacubitril[ot] OR LCZ696[ot].
**Reference:** HF RCTs in the included lists, figures and tables of up to 12 eligible reviews (same eligibility and cap rules), ceiling at the latest review's search date.
- F1: Q-mesh AND F retrieves every reference study that Q-mesh retrieves. F2: it holds at most 50% of Q-broad records.
- Reported: studies missed by Q-broad and Q-mesh, studies without a PubMed number, and the same F1/F2 on the three development modules (labelled development, not evidence).
- The protocol's anticipated ARNI trial names were seen in the protocol text; no ARNI result of the other session is known to us.
