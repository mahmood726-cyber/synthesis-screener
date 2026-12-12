# Steps only the owner or other people can do

## Before submission

1. **Decide what to publish.** The third-reviewer (AL) result is not on GitHub and is in the abstract, Methods, Table 3 and Results. See `results/provenance.md`. Either publish its report and commits (the local folder has diverged from GitHub and holds other unpublished work, so check before pushing), or remove the result, which would leave a failed test unreported.
2. **Deposit data.** Identifiers, labels, scores and reasons for every run, without abstract text.
3. **Tag a release** of the screener repository, archive it and add the DOI. Replace the public copy of this paper with this version if it should stay there.
4. **Fill every `[OWNER TO CONFIRM]`** (15 in manuscript.md): authors, affiliations, ORCID, correspondence, CRediT, funding, interests, ethics, goal wording (1% or 3%), protocol date discrepancy, retrieval dates, data deposit, release, AI statement.

## Studies that would change the verdict

5. Two people independently screen 500 to 1,000 records from held-back reviews, blind to model scores.
6. A second person re-runs the scoring on the deposited data and checks missed studies against full text.
7. A fresh test on post-cutoff reviews with protocol criteria, a pinned model and an outside registration.

## Editorial

- You are an editor of the journal: an independent editor and outside referees must handle it.
- Ask for an independent review of this text; a JATS build is still needed.
