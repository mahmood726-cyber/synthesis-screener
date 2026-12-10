# Plan: screen the trial, not just the abstract (paper, CT.gov, FDA, EMA) - 2026-12-10, proposal only, nothing here is built beyond the CT.gov part

## Reuse (portfolio recon 2026-12-10)
- Already in this repo: `registry_link.py` (validated CT.gov links + full-record card), judging page with AI criterion-by-criterion evidence, section X evidence fetchers (`scripts/43_fetch_evidence.py`: Europe PMC OA full-text Methods + CT.gov API).
- `C:\Projects\dossiergap`: FDA (Drugs@FDA) and EMA (EPAR) downloaders and extractors, corpus of 20 cardiology new drugs 2015-2024; only 3-5 clean extracted trial rows, extraction is noisy. No local extracted trial table exists.
- Net new: a per-trial evidence bundle that joins all sources and one screening decision per trial.

## What the evidence says so far (not assumptions)
- Section X (abstract + CT.gov + OA Methods, AI reviewer, 885 pool records): human share 50.2% -> 42.8% (about 15% fewer reads), but 1 more include lost (4/155 vs 3/155); pre-set bar was zero, so it failed. The lost record was a criteria-reading problem (a phase 1 study the review cited), not missing evidence.
- Linkage reach is limited by registration: on 40 older Cochrane heart records only 4 link reliably (2 more suspect); registry-era pools link far more. 12 of 17 raw links on the heart sample were background citations or date-impossible, now rejected by rule.
- Open-access full text: 5 of 31 older heart records had a PMC id; X found 286/807 OA on modern pools.

## Sources, ranked by expected value per effort
1. CT.gov card (built): design, arms, primary outcome, eligibility. Reach = registered trials with a validated link.
2. OA paper Methods/Results via Europe PMC / PMC (X code exists; Unpaywall needs a contact email, so not used): more complete than the abstract for population, comparator and outcome.
3. FDA review documents (Drugs@FDA): only for trials behind an approved drug; strongest for drug trials of the last decade (the GLP-1/SGLT2 style reviews). For screening, only trial identification and pivotal status are needed (NCT/trial name -> review exists), which is far easier than the numeric extraction DossierGap struggles with.
4. EMA EPAR: lowest priority (agree with the owner's doubt). Same drugs and similar content as FDA; add only for EU-only approvals.

## Design rule (from X)
Do NOT let extra evidence auto-exclude. Use it to (a) make each human decision faster and better informed (the judging page design), and (b) let the AI mark records as clearly out only when criteria and evidence both say so; every AI exclusion remains sampled/auditable. Decide once per trial, not per record, where records share a validated NCT.

## Next steps, each with a pre-set bar
- A. Pool linkage re-measure with the new rules (scripts/65; running 2026-12-10).
- B. Evidence bundle builder over the existing pools; report coverage per source and reads per include; bar: includes lost = 0 against the abstract-only baseline, pre-registered before scoring.
- C. FDA identification layer on top of DossierGap downloaders for approved-drug trials only; report coverage on the GLP-1 and SGLT2 pools first.
