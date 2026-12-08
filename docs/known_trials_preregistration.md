# Pre-registration AJ: does the known-trial sorting step link the right papers?

Written and committed before any record for this test was fetched.

## What is tested
`src/cardiotitan/known_trials.py` as committed in 2bebfa1, unchanged. It was designed on one GLP-1 update search; that
topic is excluded here. Only the acronym part needs testing (a registration number match is correct by definition), so the
registration number is hidden from the rule: it sees the title only.

## Trials
ClinicalTrials.gov API v2: completed, interventional, randomised, enrolment >= 1,000, condition search "cardiovascular
disease OR heart failure OR coronary disease OR atrial fibrillation OR hypertension OR stroke", with an acronym and at
least one DRUG intervention whose name does not contain "placebo". Trials of GLP-1 receptor agonists are dropped. Random
sample of 100 (seed 0) of those; a trial with no PubMed record under either search below is kept and counts as empty.

## Records (PubMed)
For each trial, as an update search for its drug would see them: records with the acronym in the title AND one of its drug
names in any field; plus records indexed with its registration number (secondary source id). At most 200 of each per trial.

## Truth
The registration numbers PubMed indexes for the record (DataBank). A link is **right** if they include the trial,
**wrong** if the record has registration numbers and the trial is not among them. Records with none have unknown truth and
are counted separately, not scored.

## Measures and bar
- Primary: share of scored links that are right, pooled over trials, with a bootstrap 95% interval over trials.
  **Pass: >= 98%.** A wrong link puts a possibly new trial in the "already have" list.
- Secondary: share of records indexed with the trial's number that the title rule finds without it; share of linked
  records with unknown truth.
- Every wrong link is listed.

## Limits
Records with indexed registration numbers are newer and better reported than others. Pooled analyses indexed under only
some of their trials will count as wrong links. This is not a test of a whole review.

## Result (2026-12-08, scripts/60_known_trials_test.py; 100 of 385 eligible trials; no AI)

- Primary: **338 of 350 scored links right, 96.6%** (95% interval 94.4 to 98.8). **Fails** the 98% bar.
- The 12 wrong links come from 7 trials. By title, several are pooled analyses or follow-on papers that name the trial but
  are indexed under another number; others are a different trial sharing the acronym (a COVID-19 "CONVINCE" trial,
  "PolyIran-Liver"). This reading of titles was done after the result and does not change the score.
- Secondary: the title alone found 338 of 706 records (48%) indexed with the trial's number. 316 linked records had no
  indexed number, so their truth is unknown.
- Consequence: an acronym-only link is a hint to be checked, never grounds to set a record aside unread. The rule is left
  unchanged; it has not been retuned on these records.
