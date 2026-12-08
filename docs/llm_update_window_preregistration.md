# Pre-registration AD: previous-meta-analysis window (update-review idea), written before any result

Date: 2026-12-05. Idea: when an earlier meta-analysis exists on the same question, its included trials are already known and new includes are mostly published after its search, so screening can concentrate on records after the earlier review's date.

## Data (existing, no new AI scoring)
- Target reviews: the 24 reviews in pools_u (14), pools_u2 (6) and pools_ab4 (4).
- Candidate previous reviews: every review in data/processed/pmc_reviews*.json, u_reviews.json, u2_reviews.json, ab_reviews.json (open-access, mined earlier), deduplicated by review id.

## Definitions (frozen now)
- Previous review of a target: among other candidate reviews with review year <= the target's year and at least 2 included PMIDs in common with the target's table-verified included list, the one with the most shared PMIDs; ties go to the later year. Targets with none have "no previous review in corpus" and are reported separately.
- Cutoff year = previous review's publication year minus 1 (search dates are not in the mined data; this is conservative).
- For each target include in the pool: covered if its PMID is in the previous review's included list; new-after-cutoff if not covered and published in or after the cutoff year; missed-before-cutoff if neither.
- Hits after cutoff: sampled negatives weighted to real-search scale, share published in or after the cutoff year.

## Bars (fixed now)
- Bar 1: among targets with a previous review, at least 98% of pooled includes are covered or new-after-cutoff (so a window-restricted screen plus the previous list loses at most 2%).
- Bar 2: hits after the cutoff are at most 50% of all hits in those targets (the window at least halves the reading).
- Both bars are reported pooled and per review; nothing is relaxed afterwards.

## Stated limits
- The previous reviews come from our own mined open-access corpus, so many targets will have none; the idea may be stronger in practice than measurable here.
- A previous review may itself be incomplete or have a narrower question; trials it did not include but which predate it are "missed-before-cutoff" and would be lost by the window.
- Publication year is a coarse proxy for the search date.

## Amendment 1 (2026-12-05, before any analysis was run; at the user's direction)
The cutoff is the previous review's **search date**, not its publication year. The search date is extracted from the previous review's cached open-access full text (data/raw/pmc/<id>.xml): the latest calendar date in a sentence of the Methods or abstract that mentions searching (patterns such as "from inception to August 9, 2023", "until March 2022", "searched ... on 14 May 2021", "through 2020-11"; a month-only date is taken as the last day of that month; a year-only date as 31 December). If no such date is found, the fallback is the publication year minus 1 (as 31 December), and that review is flagged as "fallback". Bars, targets and all other definitions are unchanged; a record counts as after the cutoff if its publication date (year, and month when available) is later than the search date, by year when only the year is known (year >= cutoff year). The count of reviews with an extracted versus fallback date is reported.

## Addendum 2 (2026-12-05, written before the true-update check is run; exploratory, not a pass/fail bar)
Question: for reviews that call themselves updates, does "previous list plus trials published after its search" cover the target's includes?
- Targets: every review in the mined corpus whose title contains "update" (20 of 425).
- Previous review: among earlier-or-same-year corpus reviews, the one with the most shared included PMIDs, requiring at least 3 shared and shared/(previous review's list size) >= 0.5 (an update should contain most of its predecessor's trials).
- Search date: extracted from the previous review's text as in Amendment 1; if none is found the review is dropped from this check (no fallback).
- For every PMID in the target's table-verified list: covered (in the previous list), new (publication year on or after the search year) or missed (neither). Publication years come from PubMed records.
- Reported: counts and the recoverable share (covered plus new) per pair and pooled. Hypothesis stated in advance: recoverable share >= 0.95. No bar is claimed; with few pairs this is descriptive.

## Addendum 2 result (recorded 2026-12-08; run 2026-12-05 with scripts/53_true_updates.py)
- 20 reviews had "update" in the title. 19 had no predecessor meeting the rule.
- 1 pair met it (PMC8069517 after PMC8240755): 7 covered, 0 new, 5 missed of 12; recoverable share 0.583 (hypothesis >= 0.95).
- Checked on 2026-12-08: this is not a true update pair. The matched "predecessor" is a same-year review of a different question (low-dose rivaroxaban in real-world studies). The rule matched on shared PMIDs only.
- Conclusion: the hypothesis was not tested. The mined corpus gave no genuine update pair, so 0.583 must not be quoted as the performance of the update-window idea.
- The addendum text and this result were committed together, so git history does not independently show that the addendum was written before the run.
