# Steps only the owner or other people can do

## Before submission (short)

1. **Decide what to publish.** The third-reviewer result is not on GitHub and is in the abstract, Methods, Table 3 and Results. Either publish its report and commits (the local folder has diverged from GitHub and holds other unpublished work, so check before pushing), or remove the result, which would leave a failed test unreported. See `results/provenance.md`.
2. **Deposit data** so readers can check the results: identifiers, labels, scores and reasons for every run and the heart-set keys, without abstract text.
3. **Push the protocols and reports, tag a release**, archive it and add the DOI. Replace the public copy of this paper with this version if it should stay there.
4. **Adjudicate by hand**, blind to scores: every missed study in runs A to E and a random sample of kept included studies. Report beside the protocol figures, not instead of them.
5. **Check the reading of the criteria texts** (`results/criteria_text_reading.txt`): it was done by the drafting assistant, one reader.
6. **Fill every `[OWNER TO CONFIRM]`** in manuscript.md: authors, affiliations, ORCID, correspondence, CRediT, funding, interests, ethics, goal wording (1% or 3%), protocol date discrepancy, retrieval dates, data deposit, release, AI statement.

## Added after the panel review

- **Second screener's agreement:** the paper now reports, without a name, a comparison with another person's update screening (Results, after the outside checks). The project record says it may be used as evidence but not published as recall. Confirm the person agrees, or remove that paragraph knowing it leaves one later test unreported.
- **Publish the later-review summaries** (sets 1 to 3) and the reports behind the later tests; several are only in the local project.
- The public README and public copy of the paper do not show the first-prompt result on the later reviews as fully as this version.

## Needs new model screening (not done, by instruction)

7. A labelled post hoc scoring run on the table-cited records dropped from runs D and E for lack of a trial label (49 and 45), to see whether recall changes.

## Fundamental: cannot be fixed from these data

8. A real-search test on enough reviews never used before (only 2 of the 7 were unused).
9. A reference standard from dual human screening of the same records.
10. A test on reviews the model cannot have seen (published after its training cut-off), with criteria from protocols, a pinned model and outside registration.
11. Novelty is limited: larger evaluations of several models exist. The paper is best read as a negative result with lessons about evaluation.

## Editorial

- You are an editor of the journal: an independent editor and outside referees must handle the paper.
- A JATS build is still needed, and someone should open the docx in Word.
