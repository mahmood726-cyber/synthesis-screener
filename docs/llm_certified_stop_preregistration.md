# Pre-registration AE: certified (hypergeometric) stopping, written before the code or any result exists

Date: 2026-12-08. Gap plan item 2. Simulation only; no new AI scoring.

## Method
Callaghan and Muller-Hansen 2020 (Syst Rev 9:273). H0: recall is below the target T. With r_AL includes found before a sample starts, k includes in a sample of n drawn from N unread records, and r = r_AL + k:
K = floor(r / T - r_AL) + 1 (the fewest includes in the sampled population consistent with H0), p = P(X <= k), X ~ Hypergeometric(N, K, n). Stop when p < 0.05.

## Data
pools_u (14 reviews), pools_u2 (6), pools_ab4 (4) with reviewer A and B scores. All have been seen in earlier tests, so this is not a fresh validation. Replicated population as in script 51 (each sampled negative repeated w times; includes once).

## Policies (all fixed now; no selection afterwards)
- P1 audit of the both-low stratum: the human reads every record with A >= 25 or B >= 25, then draws the rest in random order, testing after each draw.
- P2 score order then random: read in descending A+B until 75 consecutive non-includes, then draw the rest in random order, testing after each draw.
- P3 ranked quasi-sampling: read in descending A+B (ties at random); after each record, treat every final run of records read as if it were a random sample, and stop when the smallest p < 0.05 (the use made by the buscarpy package). The random-sample assumption does not hold here.
- Targets T: 0.95 and 0.98. 2,000 draws per review, seed 0.

## Bars (fixed now)
- V (validity): in every review, the share of draws ending with recall below T is at most 0.065 (0.05 plus 3 Monte Carlo standard errors).
- U (usefulness): pooled share of hits read is at most 10% (the bar used in AC).
- Each policy x target is reported against both bars. Nothing is relaxed afterwards.

## Prediction, stated in advance
Bar U fails for every policy. With no further includes in the sample and a large N, the share of the unread population that must be sampled is about 1 - 0.05^(1/K). For T = 0.95 and fewer than 19 includes, K = 1, so about 95% must be sampled. Most reviews here have fewer than 19 includes.

## Limits
- Recall is relative to the review authors' included trials found in the pool.
- Replicated negatives are identical records.
- Testing after every draw is repeated testing; the observed error rate is reported rather than assumed to be 5%.

## Result (2026-12-08, scripts/54_certified_stop_sim.py, 2,000 draws per review)
24 reviews, 254 includes (median 8 per review; 22 reviews have fewer than 19).

| Policy, target | Pooled recall | Share of hits read | Worst per-review miss rate | V | U |
|---|---|---|---|---|---|
| P1 audit both-low, 0.95 | 0.997 | 96.1% | 0.008 | pass | fail |
| P1 audit both-low, 0.98 | 1.000 | 96.7% | 0.050 | pass | fail |
| P2 score then random, 0.95 | 0.997 | 96.5% | 0.049 | pass | fail |
| P2 score then random, 0.98 | 0.999 | 97.2% | 0.053 | pass | fail |
| P3 ranked quasi-sample, 0.95 | 1.000 | 94.9% | 0.000 | pass | fail |
| P3 ranked quasi-sample, 0.98 | 1.000 | 95.7% | 0.000 | pass | fail |

For comparison, the both-low rule alone (no certificate) reads 30.9% of hits and loses 3 of 254 includes.

Conclusion: the prediction held. Certification is valid but not useful for single reviews of this size. The share of the unread records that must be sampled at target 0.95, when the sample holds no further includes and the population is large, is about 95% with fewer than 19 includes, 78% with 30, 39% with 100 and 17% with 300.

Check on the code: the stop points agree with a record-by-record brute force (tests/test_stopping.py). A numerical cross-check against the buscarpy package was not run; its source was read and uses the same formula.
