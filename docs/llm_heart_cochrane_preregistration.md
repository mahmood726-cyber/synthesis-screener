# Pre-registration AI: reviewer A on the Cochrane heart test set (Chan et al. 2025), written before any record is scored

Date: 2026-12-08. Data: heart_test_set.csv, doi 10.17632/7sgmg89zb6.1 (CC BY 4.0; kept local). Paper: doi 10.1017/rsm.2025.1.

## Sample (seed 0, drawn without looking at labels)
Reviews with non-missing selection criteria that mention randomisation ("randomi"): 40 drawn at random; in each, up to 50 records at random.

## Screener
Reviewer A, frozen prompt docs/llm_screen_prompt.md v1, Sonnet subagents, abstracts cut at 2,500 characters. Criteria text: review title, objective and selection criteria. Records carry opaque ids; labels are in a separate file the screeners are told not to open. Threshold fixed: kept if score >= 25.

## Outcomes and bars (fixed now)
- Primary: share of included records (label 1) kept.
  - H1: at least 96.9% (the paper's best relevance model on its whole heart set).
  - H2: at least 98% (this project's bar).
- Secondary, no bar: share kept of records excluded after full text (label 0.5; the authors passed these at screening; paper 75.6%) and of other cited papers (label 0; a stand-in for rejects; paper 6.8%).
- Intervals: bootstrap over reviews.

## Limits stated in advance
- The comparison with the paper is not head-to-head: they scored all 205 reviews; this is a sample of 40.
- These Cochrane reviews are public, so the model may have seen them in training. This can flatter the result.
- Label 0 records are not real search rejects, so nothing here estimates human workload.

## Result (2026-12-08, scripts/59_heart_report.py; run once; 40 reviews, 1,744 records, about 2.3 million tokens)

| Records | Kept at score >= 25 | 95% interval (bootstrap over reviews) | Paper, whole heart set |
|---|---|---|---|
| Included (primary) | 175 of 177 (98.9%) | 96.9 to 100% | 96.9% |
| Excluded after full text | 271 of 676 (40.1%) | 31 to 50% | 75.6% |
| Other cited papers | 32 of 891 (3.6%) | 1.5 to 6.1% | 6.8% |

- H1 (>= 96.9%) and H2 (>= 98%): both pass on the point estimate. The interval's lower end equals the paper's figure and is below 98%, so neither "better than the paper" nor "at least 98%" is established.
- The screener excluded 60% of the records the authors had taken to full text. Counting both groups the authors passed at screening, it kept 446 of 853 (52%). It does not reproduce the authors' screening decisions; it keeps their final includes while being much stricter. Whether those extra exclusions are right was not checked.
- Data faults: screeners reported at least 17 records whose abstract belongs to a different study (judged mainly on title). They are left in.
- Blinding: the screeners were told to open only their own batch files, and the key was in a separate folder, but access was not technically prevented and the transcripts could not be searched. 13 of 14 used exactly the tool calls needed to read and write their files. The one with an extra call (batches 58-62) can be removed without changing the result (164 of 166 included kept, 40.0% of full-text exclusions).
- The limits stated above still apply, including possible training-data exposure to these public reviews.

## Follow-up, fixed before any judgement: is the screener too strict?

`scripts/61_heart_strictness_sheet.py`: 30 random records that the authors read in full and the screener rejected, mixed
unmarked with 10 it kept. A clinician judges each from title and abstract: pass to full text, not, or unsure.
Reading, on the 30 rejected only (unsure counts as pass): **8 or fewer passed** (about a quarter) = the strictness is
mostly justified; **15 or more** (half) = the screener is too strict for authors' practice; in between = unresolved.
This does not measure missed included studies.

### Strictness follow-up result (2026-12-10; one clinician, owner; scripts/61 sheet, scripts/63 page)
**Not the blind check as pre-registered:** the judge saw the AI's criterion-by-criterion evidence (verbatim quotes, verdicts, bottom line) on every record before answering (advice mode "shown" for all 40; AI advice written blind to labels and scores). Anchoring on the AI cannot be ruled out. The first answers are scored; 3 later revisions are shown separately.
- Of the 30 records the screener rejected (authors had read them in full): **6 passed (5 Y, 1 U), 24 N** by first answers; 6 after revisions (4 Y, 2 U). Pre-set rule: 8 or fewer = strictness mostly justified. **Rule met** (6 of 30 = 20%).
- Of the 10 the screener kept: 9 Y, 1 N by first answers (judge agrees with the screener on 9 of 10).
- Reading: on this sample the screener's extra strictness relative to the authors' screening is mostly justified. Limits: single judge, 30 records, AI advice visible, the judge is not blinded to the project, and this does not measure missed included studies (those are in the AI and AK recall results above).
