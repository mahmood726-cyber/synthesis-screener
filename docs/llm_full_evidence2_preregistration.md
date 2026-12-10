# Pre-registration AL: confirm the full-evidence reviewer D on fresh pools, written before any evidence is fetched or scored

Date: 2026-12-10. Follows X (docs/llm_full_evidence_preregistration.md; COMPARISON.md section X), which cut the human share 50.2% -> 42.8% but lost 1 more include than rule U, failing its zero-loss bar.

## Owner judgement on X (recorded 2026-12-10, post hoc; X's pre-registered verdict is unchanged)
The one extra include X lost was PMID 30565096, a phase 1 pharmacokinetic study in healthy volunteers, cited by a review whose own criteria were randomized trials of semaglutide vs placebo in patients at increased cardiovascular risk. The owner's judgement: such a study cannot be included in a meta-analysis, so it is not a meaningful loss. This does not rescue X; it motivates this fresh test with that definition fixed in advance.

## Data (fresh for D: X ran only on pool u)
Pools u2 (579 records) and ab4 (354 records) with abstract-only scores A and B (scratchpad u2_A/u2_B/ab4_A/ab4_B). Rule U = excluded when A < 25 AND B < 25 (unchanged). Records kept by rule U with extra evidence go to reviewer D.

## Evidence (open sources only; no keys, no personal details sent)
- Registry card: ONLY registrations whose number is stated in the paper (Europe PMC data bank or abstract) AND that pass the date rule in `src/cardiotitan/registry_link.py` (paper not older than trial start minus one year). Publication-list-only links are not used (they are mostly background citations; see docs/registry_linkage_note.md).
- OA full-text Methods from Europe PMC, first 5,000 characters (as in X). Unpaywall not used.
- Coverage is reported before scoring and cannot change the rule.

## Meta-analysable label (fixed now, applied by program before any D score)
An include is flagged NOT meta-analysable if its title or abstract matches `healthy (volunteer|subject|participant|adult|men|male|women)` AND (`pharmacokinetic|bioavailab|bioequivalen|phase (1|I)\b`), or the title contains `bioequivalence`. The flagged includes are listed in the report before D scores are read. No other include is flagged and no flag is added after scoring.

## Reviewer and rule
Reviewer D = same prompt and model class as X (Opus), sees criteria + abstract + the extra evidence for that record only; no labels, no A/B scores. Rule X = exclude if rule U excludes OR (record has extra evidence AND D < 25). One run, no threshold tuning, deviations logged. Token cap about 2 million.

## Bars (fixed now)
- Hard bar (primary): among includes NOT flagged non-meta-analysable, additional includes lost by rule X relative to rule U = 0. Fail = not adopted.
- Reported with no bar: the same count on ALL includes; pool share U vs X; reads per include; results by evidence tier (registry, full text, abstract only); D-excluded count.
- Adoption also requires pool share to fall by at least 10% relative to rule U.

## Stated limits
- Evidence reaches only part of the kept records; abstract-only records gain nothing.
- Same model family as A/B. Zero lost on a few hundred includes is not a recall certificate.
- Labels are review-citation lists, which include studies a meta-analysis would not use (the reason for the flag above); other such noise stays in.
- The non-include share is an upper bound on true over-reading (eligible but uncited trials count as non-includes).
