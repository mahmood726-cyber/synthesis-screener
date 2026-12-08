# Pre-registration AF: two no-cost levers on data not used for them, written before the code or any result exists

Date: 2026-12-08. No AI scoring. Both rules are frozen as they stand in the repository.

## Levers
- L1, publication type only: exclude a record if any PubMed publication type is in `NON_TRIAL_PTYPES` (src/cardiotitan/structured.py, unchanged since 2026-12-03). The title rule that was bundled with it, and rejected, is not used.
- L2, one read per registered trial: among records a human would read, those whose own PubMed entry names exactly one and the same NCT number count as one read.

## What was seen before
L1 was only ever tested bundled with the title rule (COMPARISON, scripts/35). L2 was exploratory on development pools and marked as needing a fresh test. The pools below were scored for other questions; neither lever has been applied to them. The CLEF data are new to the project.

## Data
- Pools: pools_u, pools_u2, pools_ab4 (24 reviews, 254 includes) with the frozen both-low rule (exclude if A < 25 and B < 25).
- CLEF eHealth 2019 TAR, intervention reviews, Task 2 training and testing (github.com/CLEF-TAR/tar, MIT): real search results with human title/abstract decisions and final inclusions. Records are re-fetched from PubMed; any not returned are counted and reported. Mostly not cardiology.

## Bars (fixed now)
- A: both-low plus L1 keeps at least 98% of the 254 includes (at most 5 lost; both-low alone loses 3).
- B: L1 lowers the estimated share of real-search hits read by at least a tenth (relative), using the estimator of scripts/41.
- C: on CLEF, L1 alone drops at most 1% of final (full-text) includes, pooled over all reviews. Dropped title/abstract positives and the share of human-rejected records removed are also reported, per review and pooled.
- D: L2 lowers the number of reads among both-low survivors in the pools by at least 15% (read ratio at most 0.85). This is a pool-level count, not a real-search estimate.

## Limits
- L2 assumes a human who includes a trial then collects all its reports; reads saved this way are not decisions made by the AI.
- The CLEF reviews include some that accept non-randomised designs; none are removed after the fact.
- CLEF measures L1 alone, not the AI screener.

## Result (2026-12-08, scripts/55_cheap_levers.py)

| Bar | Result | Verdict |
|---|---|---|
| A: both-low + L1 keeps >= 98% of includes | 251 of 254 | pass, but not informative (below) |
| B: L1 cuts share of hits read by >= a tenth | 30.9% to 28.9% | fail |
| C: L1 drops <= 1% of CLEF final includes | 65 of 787 (8.3%) | fail |
| D: L2 read ratio <= 0.85 | 733 of 860 (0.852) | fail |

CLEF: 38 reviews, 73,440 records (6 not returned by PubMed). L1 also dropped 114 of 1,364 title/abstract positives (8.4%) and removed 28.2% of human-rejected records. One review of non-randomised adverse events (CD012069) supplies 51 of the 65 losses; without it (post hoc) the loss is 14 of 542 (2.6%), still above the bar. Neither lever is adopted.

Deviation: the first run read the pools' publication types as text, flagged nothing and reported share unchanged. Fixed (record_flags now rejects text) and rerun; only the pool figures for L1 changed.

## What this exposed about the pool figures (post hoc, same 24 reviews)
- The pool builder (scripts/40) removes sampled non-includes typed review, letter, editorial, comment, case report and similar before scoring: 997 of 2,561 (38.9%). So A and B cannot test those types, and the real-search estimator applies the survivors' pass rate to all hits. If that type filter is run first in use, the estimated share is 18.1% rather than 30.9%, and the filter's own losses must then be counted.
- Positives are limited to PubMed-tagged trials from 2016. Of 310 listed includes from 2016, 22 (7.1%) were never counted: 17 not tagged as a trial, 5 of an excluded type.
- Of the 288 countable includes, the AI-written search did not retrieve 28 (and 6 more were left out by the pool cap). The screener then lost 3 of 254.
- So the screening recall quoted for these sets is conditional on a trial being tagged and retrieved. The search, not the screener, is the largest measured loss.
