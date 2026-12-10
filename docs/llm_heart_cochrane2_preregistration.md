# Pre-registration AK: replication of AI on 40 different Cochrane heart reviews, written before any record is drawn or scored

Date: 2026-12-10. Same data, screener, prompt, threshold and sampling rule as AI (docs/llm_heart_cochrane_preregistration.md).
Only changes: the 40 reviews are drawn (seed 1, no labels looked at) from the eligible reviews NOT used in AI; scripts/58 and 59 take a set argument.
Token cap: about 2.3 million, same as AI. No reading of labels or the key by screeners; no prompt or threshold change after seeing results.

## Bars (fixed now)
- Replication: set 2 alone, included records kept >= 96.9% (H1) and >= 98% (H2), point estimate; bootstrap-over-reviews interval reported.
- Pooled (AI + AK, 80 reviews): included records kept, point estimate and interval. H2 on the pooled point estimate is the headline bar.
- Secondary, no bar: share of full-text exclusions (0.5) and other cited (0.0) kept, per set and pooled.
- If any included record is missed, list it with the screener's reason; no re-scoring.

## Limits stated in advance
- Same as AI: public reviews (possible training exposure), label 0 is not a real search reject, abstracts cut at 2,500 characters, screener blinding not technically enforced.
- Sets were run in sequence by the same project; a failure here would not be re-run.

## Result (2026-12-10; scripts/58 2, 59 2, 59 pooled; run once; 40 new reviews, 1,740 records, 77 batches, about 2.3 million tokens)

| Records | Set 2 alone (AK) | 95% interval (bootstrap over reviews) | Pooled AI + AK (80 reviews) | Pooled interval | Paper |
|---|---|---|---|---|---|
| Included (primary) | 155 of 158 (98.1%) | 95.6 to 100% | 330 of 335 (98.5%) | 97.0 to 99.7% | 96.9% |
| Excluded after full text | 297 of 598 (49.7%) | 39.7 to 60.1% | 568 of 1,274 (44.6%) | 37.3 to 51.9% | 75.6% |
| Other cited papers | 70 of 984 (7.1%) | 4.9 to 9.9% | 102 of 1,875 (5.4%) | 3.8 to 7.3% | 6.8% |

- Bars: set 2 alone H1 (>= 96.9%) pass, H2 (>= 98%) pass on the point estimate (98.1%; its interval lower end 95.6% is below both, so neither is established for set 2 alone). Pooled H2 headline bar: pass on the point estimate (98.5%); the pooled interval's lower end (97.0%) is above the paper's 96.9% by a hair and below 98%.
- Missed includes in set 2 (3): CD013636 dietary advice (score 20), CD011094 GLA in colorectal cancer (15), CD009671 selenium plus n-3 (10). Two more in the earlier set: CD009502 vagal manoeuvres (22), CD013004 BEAUTIFUL subanalysis (18). All five scored below 25; at threshold 20, pooled kept share is 99.1%.
- The screener is again much stricter than the authors' own screening on records they took to full text (44.6% kept vs 75.6%); whether those extra exclusions are right is the strictness follow-up, still awaiting judgements.

### Deviations (disclosed)
- Batches 54-59: the first screener read abstracts cut to about 900-1,100 characters, against rule 1 of the prompt (full abstracts, cap 2,500). Found before any label was opened. Those six outputs were set aside (data/raw/heart_run2/truncated_read_54_59/, not scored) and the six batches were re-screened in full by a new agent; the scored results use the re-screen only. Not an outcome-driven re-run, but it is a second pass on 150 records.
- Four screener agents ran at once for part of the run (one over the project limit of 3); file scopes did not overlap.
- Screener blinding is the same as in AI (told not to open the key; not technically prevented). One agent also wrote a helper script and text dumps of its own inputs to its scratch folder.
- Some abstracts are cut off in the source data itself (for example r1177, r1184, r1211, r1212, r1249); scored as given.
- Possible training-data exposure to these public Cochrane reviews still applies.
