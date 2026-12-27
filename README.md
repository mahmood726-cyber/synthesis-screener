# Synthesis Screener

## Use in future PSX reviews within AMS

Synthesis Screener is a screening-support prototype for the Ahmad Meta-analysis System (AMS). PSX remains the independently human-checked screening and extraction workflow, and Ahmad Meta is the statistical analysis engine. The prototype name and existing research records are unchanged.

Apply the [PSX playbook's independent screening rules](https://github.com/mahmood726-cyber/e156-ecosystem-starter/blob/main/docs/psx-review-playbook.md#3-run-genuinely-independent-human-screening). In this workflow the tool may order records and highlight likely eligibility evidence after a search is signed off; final decisions and adjudication are independently human. No auto-exclusion or projected benchmark count can be counted as human-reviewed. Distinguish historical prototype experiments below from the workflow in use; disclose permitted AI, and do not use Claude for PSX reviews.

*Synthesis Screener was formerly CardioTitan. The folder and code package still use the old name, as do dated records.*

A research prototype for title/abstract screening of **cardiology interventional RCTs**, searching only PubMed/MEDLINE and
ClinicalTrials.gov (ISRCTN is a minor third source and is not yet implemented). It is **not** a validated replacement for human screening.

## Correction (12 December 2026): runs A and B were scored wrongly
The scoring scripts for the two sealed runs matched model scores to records by PMID alone, so a record screened for two reviews took the later review's score for both. Re-scoring the stored outputs on review and PMID together (post hoc; nothing was screened again) gives, at score < 25:

| Run | Registered recall | Corrected recall | Specificity, registered to corrected |
|---|---|---|---|
| A (narrow topic pools) | 96.8% (8 of 252 missed) | **99.2%** (2 of 252; 95% CI 97.2-99.8) | 69.6% to 67.4% |
| B (realistic pools) | 97.75% (6 of 267) | **98.1%** (5 of 267; 95% CI 95.7-99.2) | 99.1% to 99.2% |

**The goal is still not met.** It asked for 99% recall with at most 1-3% of records needing a human. Run A's projected human share is 15.6%; run B's recall is below 99%; neither lower interval limit reaches 99%. The registered figures stay the registered results and the committed `outputs/*.json` are unchanged. Scripts 16-19 and 23 now key scores on review and PMID. Evidence: `journal-issue1/04-synthesis-screener/`.

## Results from 2026-12-08
- **Cochrane heart test set** (40 reviews, 1,744 records, one reviewer prompt): kept 175 of 177 included studies (98.9%, 95% CI 96.9-100) but only 40% of the records the authors went on to read in full. Public reviews, so training exposure is possible. `docs/llm_heart_cochrane_preregistration.md`.
- **Known-trial hint for update reviews** (`cardiotitan.known_trials`): matching a trial's acronym in a title was right for 338 of 350 scored links (96.6%), below the 98% bar set beforehand. Use it as a hint to check, never to set records aside. `docs/known_trials_preregistration.md`.

## Read this first: real searches are harder than the sample pools (2026-12-03)
Earlier numbers in this README ("~30-42 human reads per 1,000 records") came from broad MeSH-OR sample pools. On the authors' **real PubMed searches** (7 reviews, 1,004 sampled records, 83 includes) the screener's recall was
**98.8% (95% CI 93.5-99.8%)** but specificity was only **84.4%**, so a human must read ~17% of records: about **58 min at 20 s per record for a 1,000-record search**, and 2-3 hours for searches of several thousand records. The
one-hour budget is met for only 3 of the 7 real searches. 99% recall is not demonstrated (pooled 98.1%, CI 96.9-98.9%). Details: `docs/COMPARISON.md`.

**With a two-hour human budget (budgeted screening):** score < 20 gives recall ~99.1% (752 table-verified includes, all runs) and fits 4 of the 7 real searches (sizes up to ~2,100 records) at 20 s/record; searches of several thousand
records need score < 30-35 (recall ~97-98%). Choose the lowest threshold whose pass count fits your budget (`cardiotitan.operating.choose_budget_threshold`). See `docs/COMPARISON.md`.

## Status (honest summary, 2026-12-03)
The original target was 99% recall with at most 1-3% of records needing a human. **That target was not reached.**

| Method (sealed reviews unless stated) | Recall | Share of negatives auto-excluded | Human share |
|---|---|---|---|
| Lexical + MedCPT embeddings + LightGBM, thresholds fit by cross-fitting (24 sealed reviews) | 100% (excludes ~nothing) | 0.02% | ~100% |
| Claude screener (Sonnet subagents), review's own eligibility text, threshold score < 25 (24 sealed reviews, 252 includes, pre-registered, run once) | 99.2% (2 of 252 missed; registered 96.8%, 8 missed) | 67.4% (registered 69.6%) | ~16% (projected; registered ~15%) |
| same, threshold score < 30 | 98.0% (registered 96.0%) | 72.6% (registered 75.2%) | ~14% (projected; registered ~13%) |

Read these numbers carefully:
- Negatives are *topical PubMed pools*, not real search results, and they contain unlabeled eligible trials, so specificity is a **lower bound**.
- Positives came from tables of open-access meta-analyses and from resolving Cochrane study labels. Of the 8 includes "missed" under the registered (faulty) scoring, 4 are confirmed in their review's own
  characteristics table (real misses, mostly because the abstract's criteria are narrower than what the authors included), 3 belong to reviews with no such table
  (unverified) and 1 is a Cochrane author-year match. That breakdown has not been redone for the 2 misses left after the correction. A blinded clinician adjudication sheet
  (generated by `scripts/18_make_adjudication_sheet.py`; not published because it contains PubMed abstracts) is meant to measure the rest; it is **unfilled**.
- Human share for the Claude screener is *projected* from per-review specificity at the real pool size; it was not measured on real search results.
- Sealed set: 24 reviews / 13 independent clusters / 252-267 includes, below the pre-registered bar of 30 reviews; the real Cohen gold pools were never evaluated.
- Claude screening needs the review's real eligibility criteria. Criteria guessed from secondary documents lost 19 of 25 includes (exploratory, discarded).

See `docs/COMPARISON.md` for how this compares with TITAN-SR, single/dual human screening and published LLM screeners.
Intended workflow if used: AI first pass excludes (score < 25), a human second reviewer screens only the AI-passed records.

## Latest result (2026-12-03): realistic search-like pools, pre-registered, sealed, run once
Claude (Sonnet) first-pass screener, AI excludes if score < 25; 24 sealed reviews, 2,682 records, 267 includes: **recall 98.1% (95% CI 95.7-99.2%)**, specificity 99.2% (98.5% on individually-judged negatives) (corrected; registered 97.75%, 99.1%, 98.3%),
about **30-37 human reads per 1,000-record search (~10-15 min at 20 s/record)**. The pre-registered one-hour goal is met; the 99%-recall goal is **not**.
Important limits: the pools may be easier than a librarian-built search (on tight topical pools specificity was ~70%, i.e. ~300 reads per 1,000); some agents bulk-labelled obviously off-topic records;
24 reviews / ~13 independent clusters; human time per record is an assumption. Details and caveats: `docs/COMPARISON.md`.

## Newest result (2026-12-03): fresh-review A/B test, pre-registered, run once
On 20 never-screened reviews (2,328 records, 179 includes) the Claude first-pass screener reached **recall 91.6% on all labels** (union with a recall-oriented second reviewer: 92.7%), specificity ~98%, about 36-42 human reads per 1,000 records.
The pre-registered success criterion (union recall >= 99%) was **not met**. Most of the gap is label error in Cochrane study matches (9 "misses" were not corticosteroid trials at all); on the 349 includes whose labels come from reviews' own
characteristics tables (37 reviews, fresh + sealed) recall is **98.0% (95% CI 95.9-99.0%)**. The 99% target is therefore not demonstrated. Details, caveats and the post-hoc stratification: `docs/COMPARISON.md`.

## Newest pooled estimate (2026-12-03): 754 table-verified includes across 69 reviews
Reviewer A (frozen prompt), exclude if score < 25: **recall 98.1% (95% CI 96.9-98.9%)**, specificity ~98.5-99%, about 32-40 human reads per 1,000 records (~11-14 min at 20 s per record) on broad-search pools.
The latest never-screened batch of 25 reviews alone reached 99.06% (97.3-99.7%), but the pooled lower bound is 96.9%, so **99% recall is not demonstrated**. See `docs/COMPARISON.md`.

## What is reusable
- `data/processed/universe.parquet` (built by `scripts/13`): 121,300 rows = 24,898 CT.gov interventional cardiology RCTs with structured PICO
  (population complete; outcomes 98.8%; comparator typed for 82.9%, the rest flagged missing) + 96,402 PubMed-only RCT records with PICO left null.
  49% of registry trials link to PubMed. Raw data are not committed (gitignored).
- Offline PubMed/CT.gov universe builders, label->PMID resolver, PMC meta-analysis miner, leakage-guarded corpus builder (PMID/DOI/NCT level),
  pre-registered split (hash of the cluster key), freeze-then-evaluate-once script, blinded LLM batch builder and scorer.
- Tests: `python -m pytest tests -q` (unit tests pass; `tests/test_blinded_acceptance.py` encodes the original goal and still fails by design).

## Pipeline (scripts/)
01 inventory Pairwise70 reviews -> 02 cardiology whitelist -> 04a/04b CT.gov and PubMed universes -> 06 corpus -> 07/07b grouped-CV baselines ->
08 MedCPT embeddings -> 14 freeze + sealed eval (lexical/embedding model) -> 15-17 LLM screening batches and pre-registered scoring ->
18 adjudication sheet. See `docs/SPEC.md`, `docs/PLAN.md`, `docs/llm_sealed_preregistration.md` and `PROGRESS.md`.

## Known limits
No GPU (CPU-only fine-tuning not attempted); PubMed v1 cache had an identifier-parsing bug (v2 fixes it); only 42% of Cochrane-listed included trials resolve into the
PubMed universe; existing open-access meta-analyses cover ~0.6% of the universe (no saturation yet); records carry no publication year in LLM batches.

## Reproducing
Data are not in the repo. Set `CARDIOTITAN_P70_DATA` (Pairwise70 `.rda` directory) and optionally `CARDIOTITAN_RAPIDMETA_DIRS`, then run scripts in numeric order (see Pipeline). Network calls use PubMed E-utilities,
the ClinicalTrials.gov v2 API and Europe PMC; cached under `data/raw/` (gitignored). `python -m pytest tests -q`: tests that need the built corpus fail with an explicit "BLOCKER" message until the pipeline has been run.
LLM screening runs used Claude subagents with the frozen prompts in `docs/`; the screener is not an API client in this repo.

License: MIT. Contributions and independent validation (especially on real librarian-built searches) are welcome.

<!-- journal-issue1:start -->
## Journal paper(s) from this project

This project has journal paper work in [journal-issue1/](journal-issue1/README.md). Read it before starting new analysis or writing. Nothing is peer reviewed or accepted. Status on 16 December 2026:

- `04-synthesis-screener`: REVISED 12 Dec; AI review: minor revision, no blocking items; fresh independent AI review 22 Dec: minor revision (fixes applied, not re-reviewed; AI review is not peer review)

Portfolio target: 40 papers at PMC flagship quality.
<!-- journal-issue1:end -->
