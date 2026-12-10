# Registry linkage: publication lists contain background citations (2026-12-10; exploratory, 40 Cochrane heart records)

Probe: the 40 strictness-sheet records. Title -> PubMed PMID (31/40 found), then NCTs from PubMed's own field, the paper's text, and the local
CT.gov file's publication lists (`pmids`), then CT.gov API v2 citation types per link.

- Raw links: 12/40 records had an NCT (CT.gov publication lists supplied all 12; PubMed's NCT field 4; text 4). These are **17 record-NCT pairs; 12 were date-impossible** (paper older than the trial start) and 11 were typed BACKGROUND by CT.gov.
- After the rules in `src/cardiotitan/registry_link.py` (RESULT/DERIVED or number printed in the paper, AND paper not older than trial start - 1 year): **4 validated, 2 suspect (typed RESULT but the paper predates the trial), 34 none**. 10 of the unlinked papers date from 2004 or earlier; 9 did not resolve to a PubMed record.
- PMC open-access full text: 5/31 had a PMC id, 3 an OA body, 0 stated an NCT -> no gain on this sample.
- Local AACT snapshot is not present on this machine (only `~/AACT/download.log`); the CT.gov v2 API was used for citation types and full records instead.

**Caution for earlier results:** the reverse PMID->NCT map built from `ctgov_cardio.jsonl` (77,229 PMIDs; COMPARISON.md study-level linking, "680 to 758 records with an NCT") has no citation type, so it can include BACKGROUND citations. Numbers that used it (not the validated RESULT/DERIVED links) may overstate linkage. Not re-run.
Limits: 40 records from older academic heart reviews; registry-era drug pools link far more often (30-50% in earlier pools).

## Registry-era pools re-measured (scripts/65, 2026-12-10; pools real + u + u2 + ab4, 2,822 records, 337 includes)
- Records with a raw NCT link: 517 (18.3%); validated by the registry_link rules: 452 (16.0%); suspect 15. Includes: 140 raw -> 107 validated (31.8% of 337).
- By source: 571 pairs where the paper states its own NCT (593 pairs validated overall); **313 pairs found only through CT.gov publication lists: just 22 validated (7%)**. The local reverse-PMID map is mostly background citations, so earlier figures built from it (COMPARISON.md study-level linking, 680 -> 758) overstate linkage; the stated-in-paper links are reliable.
- Per pool, validated / records: real 108/1004, u 190/885, u2 122/579, ab4 32/354 (includes validated: 24/83, 48/155, 29/67, 6/32).
- CT.gov API v2 was the source of citation types (AACT snapshot absent). Pairs: outputs/pool_linkage_pairs.csv (record-level, ids only).
