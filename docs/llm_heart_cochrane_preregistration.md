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
