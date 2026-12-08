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
