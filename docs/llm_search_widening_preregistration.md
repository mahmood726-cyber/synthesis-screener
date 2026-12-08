# Pre-registration AG: widening the search from trials already found, written before the code or any result exists

Date: 2026-12-08. No AI scoring.

## Question
Can PubMed's own links, followed from the included trials that screening has already found, recover included trials the AI-written search missed?

## Data
The 24 reviews of pools_u, pools_u2 and pools_ab4, with their saved search queries, date window and RCT filter.
- Missed includes (the target): the review's listed trials that count as positives under scripts/40 (PubMed-tagged trial, no excluded type, 2016 onward) and are not in the search result. About 28.
- Seeds: the includes that were retrieved and that the both-low rule keeps (the ones a human would confirm). Reviews with no seed or no missed include stay in the totals.

## Widening (one round)
For each seed: (a) PubMed similar articles, the 20 highest scored; (b) its reference list; (c) papers citing it. Candidates are the union, minus the original search result, restricted to the same date window and RCT filter. No publication types are removed.

## Bars for the primary method (a + b + c), fixed now
- G1: recovers at least half of the missed includes.
- G2: adds at most 20% to the number of records of the original searches, pooled.
Both are needed to adopt it. Per-review figures are reported.

## Descriptive only
Each link type alone; similar-article cut-offs of 50 and 100; and how many of the 2016-onward listed trials that are not counted as positives (not tagged as a trial, or excluded type) are in the original search or the widened set.

## Limits
- Recovered trials still have to pass the screener, which is not measured here.
- PubMed links are as they stand today, so citing papers that appeared after the original search can only add candidates inside the date window.
- Relevance is the review authors' inclusion list.
