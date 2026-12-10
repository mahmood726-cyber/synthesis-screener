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
