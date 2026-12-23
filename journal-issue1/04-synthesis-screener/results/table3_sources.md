# Table 3: source lines per row

Evidence class: R, report file read by code in this package; C, recomputed from stored outputs; U, unverified summary (line copied from the project's comparison document, not recalculated).
Paths are relative to the screener project folder, which is not part of this package. A row with no matching line is stated as such.

## Two prompts plus an adjudicating model, real-search pools (class U)
- docs/COMPARISON.md:262: `| **Two reviewers + adjudicator (pre-registered)** | **3 / 92** | **96.7% (95% CI 90.8-98.9%)** | **5.6%** |`

## Revised version of the adjudicator approach, on new pools (class U)
- docs/COMPARISON.md:272: `| **Rule v2 (pre-registered)** | **7 / 116** | **93.97% (88.1-97.0%)** | **2.6%** |`

## Trial registry as a screening source (class U)
- docs/COMPARISON.md:321: `- Registered-recall at retrieval: 69/96 validated included NCTs = 0.719 (Wilson CI 0.622-0.799). Pre-set bar >=0.95 for a screening source: NOT met -> registry is an ADJUNCT only.`

## Exclude only if both prompts score below 25; 14 new drug reviews (set 1) (class R and C)
- docs/COMPARISON.md:368: `Setup: 14 mined, never-used drug reviews (selection frozen before scoring); one blind AI searcher query per review (+ Cochrane RCT filter, 2016+ window); pools = retrieved table-verified trials (cap 40) + random sample of other hits (cap 100/review) = 885 records, 155 includes. Reviewers A (v1) and `
- docs/COMPARISON.md:368: `Setup: 14 mined, never-used drug reviews (selection frozen before scoring); one blind AI searcher query per review (+ Cochrane RCT filter, 2016+ window); pools = retrieved table-verified trials (cap 40) + random sample of other hits (cap 100/review) = 885 records, 155 includes. Reviewers A (v1) and `

## Opus as third reviewer on borderline records (class U)
- docs/COMPARISON.md:376: `Pre-registered in `docs/llm_third_reviewer_preregistration.md` before any reviewer-C score existed. Rule W: on kept records with max(A,B) < 60 (186 records, 33 includes), also exclude if an Opus reviewer C scores < 25. Bar 1: zero additional includes lost.`

## Read in score order, stop after 75 records; 6 reviews (set 2) (class U)
- docs/COMPARISON.md:461: `| Stop after 75 consecutive non-includes (primary) | 100% (67/67) | 0 | 39.7% | 12.4 |`
- docs/COMPARISON.md:461: `| Stop after 75 consecutive non-includes (primary) | 100% (67/67) | 0 | 39.7% | 12.4 |`

## Same rule on 4 large searches (set 3) (class U)
- docs/COMPARISON.md:503: `- **Test, chosen policy S, K = 75:** recall 62.5% (20 of 32), share 2.3%. **Both bars not met (recall bar failed).** CAL gave the identical 62.5% / 2.3% at K = 75 and at every K within 0.5 percentage points; recall on the large searches only recovers with K = 300 (84%) at 12% of hits, and not beyond`

## Active learning on top of the scores (class U)
- docs/COMPARISON.md:435: `Prompted by a literature survey (CAL/ASReview, Repke 2026 stopping-rule benchmark, Bron et al. LLM-seeded CAL, e-discovery elusion sampling). Finding from the survey: no published method certifies >=95% recall per review at under 10% human reading; sub-10% figures come from oracle-stopped active lea`

## Previous review's list to narrow the search (class R)
- outputs/ad_report.json:11: `"recoverable_share": 0.5817,`

## Third reviewer with registry or full-text evidence (class R)
- outputs/al_report.json:4: `"D_excluded_includes": 3,`
