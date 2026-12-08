# Pre-registration AH: similar-articles widening on reviews AG did not use, written before the code change or any result

Date: 2026-12-08. No AI scoring. Follows AG, where similar-100 looked best among the descriptive methods (chosen after seeing AG).

## Data
The 22 reviews with saved AI-written searches (ab_search) that are not among AG's 24. From the search survey: 194 countable includes, about 5 of them not retrieved.

## Method (one, fixed)
PubMed similar articles, the 100 highest scored per seed, same date window and RCT filter, minus the original result.
Seeds: every retrieved countable include (at most 40 per review). There are no screener scores for these reviews, so this assumes the screener and human would have confirmed them (in AG the both-low rule kept 251 of 254).

## Bars (same as AG)
- G1: recovers at least half of the missed includes.
- G2: adds at most 20% to the records of the original searches, pooled.

## Stated in advance
With about 5 missed includes, G1 is very weak evidence either way. G2 is the informative bar here.

## Result (2026-12-08, scripts/57_search_widening_confirm.py)
22 reviews, 13,822 original hits, 189 seeds, 5 missed includes (in 3 reviews).
- G1: 5 of 5 recovered: pass (weak, as stated above).
- G2: 3,403 records added, +24.6%: fail (bar 20%; AG's descriptive figure was +9.7%).
By the pre-set bars the method is not adopted. Across AG and AH, similar-100 reached 27 of 37 missed includes; the AG part of that was chosen after seeing it.
