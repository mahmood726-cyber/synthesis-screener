# Title and abstract screening of cardiovascular trial reports with a large language model: a prototype that did not reach its accuracy goal

**Article type:** Research methods.

**Author:** Mahmood Ahmad [OWNER TO CONFIRM: full author list and order]

**Affiliations:** Royal Free Hospital, London, United Kingdom; Tahir Heart Institute, Rabwah, Pakistan [OWNER TO CONFIRM]

**ORCID:** [OWNER TO CONFIRM: 0000-0001-9107-3704 or 0009-0003-7781-4478]

**Correspondence:** [OWNER TO CONFIRM: name and e-mail address to publish]

**Keywords:** Systematic Reviews as Topic; Randomized Controlled Trials as Topic; Cardiovascular Diseases; Large Language Models; Natural Language Processing; Sensitivity and Specificity

## Abstract

**Background:** Screening takes much of the time of a systematic review. We set out to build a screener for cardiovascular randomised trials that would keep at least 99% of included studies while leaving at most 3% of records for a person to read.

**Methods:** A large language model (Claude Sonnet) scored each record from 0 to 100 against the review's title and methods text; records scoring below 25 were excluded. The reference standard was the list of studies each published review included. Five main runs (A to E), each with a protocol committed before screening, used held-back reviews with narrow and broad record pools, new reviews, and the review authors' own PubMed searches. Two samples of 40 Cochrane heart reviews were also screened. Recall concerns only included studies present in the record pools.

**Results:** The goal was not met. As obtained under the protocols, recall was 96.8% (244 of 252) and 97.8% (261 of 267) on 24 held-back reviews, 91.6% (164 of 179) on 20 new reviews, 99.1% (317 of 320) on 25 further reviews, and 98.8% (82 of 83) on seven real searches. Specificity was 69.6% on narrow pools, 98.0% to 99.1% on broad sample pools and 84.4% on real searches. After the results, we found a scoring fault in the first two runs; corrected figures (post hoc) were 99.2% and 98.1%. Post hoc pooling of runs B to E gave 825 of 849 (97.2%). In the two heart-review samples the screener kept 330 of 335 (98.5%). A later test of an added third reviewer on further records lost 3 of 99 included studies and failed. Projected reading fitted within one hour for three of the seven real searches.

**Conclusions:** The screener did not demonstrate 99% recall, and on real searches it left far more than 3% of records for a person. The reference standard is the reviews' own lists, not a human screening, and the reviews may be in the model's training data. It is a research prototype and should not replace human screening.

**Registration and funding:** Not registered externally; protocols were committed to the authors' own repository. Funding: [OWNER TO CONFIRM].

## Introduction

A single human reviewer screening abstracts misses relevant studies. In a randomised crowd study, single screening had a sensitivity of 86.6% and dual screening 97.5% [1]. A methodological review found a median of 5% of studies missed by single screeners, with a range of 0% to 58% [2]. Automation has been studied for two decades [3,4]. Classifiers that recognise randomised trials can remove much of the work at high recall [5,6], but they do not judge whether a trial answers a particular review question.

Large language models can be given a review's eligibility criteria in ordinary language. Reported performance varies with the model, prompt and review. With GPT-3.5 Turbo on five reviews, a sensitivity-oriented rule reached 94.6% to 99.8% sensitivity at 2.2% to 46.6% specificity [7]; other studies report lower sensitivity for included papers [8] or large differences between models and criteria [9]. A purpose-trained encoder ensemble, TITAN-SR, has been reported to reach a median specificity of 90.2% at 99% recall on 3,434 test reviews; its developers declare a commercial interest [10]. A joint position statement of four evidence-synthesis organisations asks that artificial intelligence (AI) be used with human oversight, shown not to compromise rigour, and reported transparently [11].

Our goal, fixed before model testing, was a screener for cardiovascular randomised trials, using PubMed and trial registers only, with recall of at least 99% (pooled and averaged over reviews), at least 95% of reviews reaching 95% recall, and at most 3% of records read by a person, on at least 30 held-back reviews and 500 included studies [OWNER TO CONFIRM: the project record states the human share as 1% to 3%; 3% is used here].

The intended use is as a first pass: the model excludes clear non-matches and a person reads everything it keeps. It was not tested as a replacement for full-text screening.

## Methods

### Design

This is a retrospective study of screening accuracy using published reviews. Figure 1 shows the design of runs A to E. The index test is the model's decision; the reference standard is inclusion of the study in the published review. The STARD 2015 checklist [12], adapted to a screening tool, is in Appendix 1.

### Reviews and the reference standard

Reviews were cardiovascular meta-analyses from two sources: Cochrane reviews whose included-study labels (author and year) we matched to PubMed records by program, and open-access articles in PubMed Central (PMC) whose tables cite the included studies with PubMed identifiers (PMIDs). Topics were selected by automated rules, and some sit at the edge of cardiology (for example, diet or exercise in older people). For runs D and E only studies cited in a table of characteristics of included studies were counted as included.

Before any model was run, reviews were assigned to development, validation or held-back ("sealed") groups by a hash of an identifier for each cluster of reviews that shared trials. Records of non-trial publication types (for example reviews, editorials and letters) were removed from the record universe. Recall is therefore conditional on the included study being a PubMed record that survived these steps, and, in run E, on the search having retrieved it.

### Record pools

- **Run A (narrow topic pools):** 24 held-back reviews; up to 20 included studies and up to 60 randomly drawn topic records per review; 1,034 records (760 different PMIDs), 252 included.
- **Run B (broad search-like pools):** the same 24 reviews; a broad PubMed search (subject headings joined with OR, plus a trial filter) sampled to at most 150 records; included studies were guaranteed to be present; 2,682 records, 267 included. This was a second look at the same reviews.
- **Run C (new reviews, two prompts):** 20 reviews never screened before; 2,328 records, 179 included.
- **Run D (new reviews, table-checked):** 25 PMC meta-analyses never screened before; 2,853 records, 320 included.
- **Run E (authors' own searches):** seven PMC meta-analyses that printed a PubMed strategy which could be extracted, returned 100 to 20,000 records and retrieved at least 60% of the table-listed trials; included studies retrieved by the search (cap 40) plus a random sample of other hits, 1,004 records, 83 included.

Records not listed as included were counted as excluded. Some of them are probably eligible, so specificity is likely to be underestimated.

### The screener

The model was Claude Sonnet (model identifier claude-sonnet-5-5), run as agents inside the Claude Code program in December 2026. It was not called through a fixed programming interface, so temperature and other sampling settings were not controlled and runs cannot be repeated exactly. Each agent received batches of records (title and abstract) and the criteria text: the review's title and the methods-side parts of its own abstract, cut at 2,200 characters, with sentences reporting effect sizes removed. Review authors' full eligibility criteria were not used in runs A to E. Publication year was not given.

The model returned a score from 0 to 100 (its judgement of the chance a careful screener would pass the record to full text) and a short reason. The prompt (version 1) told it that missing a relevant study is far worse than passing an irrelevant one. A second, more inclusive prompt (version 3) was added in run C. Both prompts are in the repository. The cut-off (exclude below 25) was chosen on eight development reviews (586 records, 103 included) and then fixed.

Agents were given files without labels and were told not to open the answer file. Access was not technically prevented. A search of the saved agent transcripts found no tool call that read an answer file in the screening runs for which transcripts exist.

### Protocols written in advance

Each run had a written protocol, committed to the version-control history before its first screening agent started. These are not external registrations. The public repository was created after runs A and B had started, so a reader can check the order of those two only from the commit history supplied by the author. The dates written inside the files for runs A to E are one day later than the commit timestamps [OWNER TO CONFIRM: reason]. The success rules were: run A, pooled recall of at least 99% and at most 3% of records read; run B, pooled recall of at least 97% and at most 60 minutes of reading (at 20 seconds a record) for a 1,000-record search; run C, recall of at least 99% when a record is excluded only if both prompts exclude it, and at most 60 minutes; run D, no goal claimed in advance, the question being whether the lower interval limit supported 99% recall; run E, no pass mark. "Registered" below means the result as obtained under these protocols.

### Measures and analysis

Recall (sensitivity) is the share of included studies kept; specificity is the share of other records excluded. We give Wilson 95% intervals [13]; they ignore clustering of studies within reviews and so are too narrow. For pooled estimates we also give a bootstrap interval that resamples whole reviews. For run B and later broad pools, reading per 1,000-record search was projected assuming 2% of records are includes plus a 0.2% audit of exclusions. For run A it was projected to each review's full pool size. For run E the sample pass rate was applied to each search's actual number of hits. Time per record (20 seconds) is an assumption; no person was timed.

### Correction to the scoring of runs A and B (post hoc)

While preparing this report we found that the scoring scripts for runs A and B matched model scores to records by PMID alone. When the same record appeared in more than one review, the score from the later batch overwrote the earlier one, although each had been judged against different criteria. We re-scored both runs matching on review and PMID together, using the stored model outputs; nothing was screened again. In every batch the criteria title agreed with the review to which the corrected scoring assigns it. The figures obtained under the protocols, with the faulty matching, remain the registered results and are given first; the corrected figures are given beside them. The correction was made after the results were known and it improves recall, moving run A from below to above 99%, so it should be read with that in mind even though matching by PMID alone was plainly an error. The development scoring script used the same matching. We re-checked the cut-off on the three stored development runs (eight reviews, 586 records, 103 included, screened twice; four reviews, 1,434 records, 50 included): matching on review and PMID changed no count of missed included studies at any cut-off from 15 to 40, and specificity by at most 0.001. In those runs no record was shared by two of the eight reviews and three were shared in the four-review run, so the fault could hardly act there. The choice of 25 is therefore not altered by the fault; the rule that led to 25 is recorded only in project notes.

### Other departures from protocol

- Run A: the agent screening ten batches reported reading shortened abstracts. Before any score was examined, those batches were screened again; the second set is used. The addendum required both to be reported: with the first, shortened-abstract outputs, recorded recall was 97.2% (245 of 252) and specificity 70.3%. In the set used, two of 35 batches had an identical score and reason for more than 60% of records.
- Run A: the protocol also named specificity at 99% recall (descriptive); the scoring script did not produce it and it is not reported.
- Run B: in many batches most records received an identical score and reason, consistent with an agent labelling off-topic records in bulk. By our count this affected 39 of 77 batches (1,119 records, including one included study). On the 1,297 other-record decisions outside these batches, specificity was 98.5%, or about 37 reads per 1,000.
- Runs A and B: in 17 of 24 reviews the criteria text still contained some of the review's results, such as effect sizes. A check recorded in the project, on five reviews, found the same recall with and without them. Which trials were included was not shown.
- Run C: the protocol required batches with more than 60% identical outputs to be screened again; none was found.
- The held-back set had 24 reviews (13 independent clusters), not the 30 the goal required.

### A third reviewer and other attempts

We also tested a conventional model (word features and MedCPT embeddings [14] with gradient boosting) once on the held-back reviews, and several two-reviewer, adjudicator, third-reviewer and stopping rules. The last was a confirmation test with a protocol of 10 December 2026. It used two further pools (933 records, 99 included studies) on which the two prompts had been scored but the third reviewer had not. A third reviewer (Claude Opus) rescored records that the two-prompt rule had kept and for which a trial registry entry or open full-text methods were available. It was to be adopted only if it lost no further meta-analysable included study.

### Heart reviews from an outside data set

Separately from runs A to E, the screener was applied with the first prompt to two random samples of 40 reviews each from the heart test set of Chan and colleagues [15,16]; the second sample was drawn from reviews not used in the first. Each had a protocol in the repository (8 and 10 December 2026), with the same cut-off. The primary question was the share of included studies kept, with the paper's reported 96.9% and a bar of 98% as reference points. In the second sample, six batches were first read with shortened abstracts and were screened again before any label was opened.

## Results

### Main runs

Table 1 gives the counts and Figure 2 the recall estimates. Rows marked "registered" are the results as obtained under the protocols.

**Table 1.** Decisions at the fixed cut-off (exclude if score below 25) against inclusion in the published review. TP, included and kept; FN, included and excluded; FP, not included and kept; TN, not included and excluded. Intervals are Wilson 95%. "Mean" is recall averaged over reviews.

| Run | Reviews | TP | FN | FP | TN | Recall % (interval) | Mean recall % | Specificity % (interval) | Reviews with recall of 95% or more |
|---|---|---|---|---|---|---|---|---|---|
| A, registered | 24 | 244 | 8 | 238 | 544 | 96.8 (93.9 to 98.4) | 96.8 | 69.6 (66.3 to 72.7) | 17 of 24 |
| A, corrected (post hoc) | 24 | 250 | 2 | 255 | 527 | 99.2 (97.2 to 99.8) | 99.2 | 67.4 (64.0 to 70.6) | 22 of 24 |
| B, registered | 24 | 261 | 6 | 22 | 2393 | 97.8 (95.2 to 99.0) | 98.2 | 99.1 (98.6 to 99.4) | 20 of 24 |
| B, corrected (post hoc) | 24 | 262 | 5 | 20 | 2395 | 98.1 (95.7 to 99.2) | 98.6 | 99.2 (98.7 to 99.5) | 21 of 24 |
| C, prompt 1, registered | 20 | 164 | 15 | 35 | 2114 | 91.6 (86.6 to 94.9) | 93.4 | 98.4 (97.7 to 98.8) | 15 of 20 |
| C, prompt 3, registered | 20 | 166 | 13 | 44 | 2105 | 92.7 (88.0 to 95.7) | 94.7 | 98.0 (97.3 to 98.5) | 16 of 20 |
| D, registered | 25 | 317 | 3 | 27 | 2506 | 99.1 (97.3 to 99.7) | 99.1 | 98.9 (98.5 to 99.3) | 22 of 25 |
| E, registered | 7 | 82 | 1 | 144 | 777 | 98.8 (93.5 to 99.8) | 97.6 | 84.4 (81.9 to 86.6) | 6 of 7 |

**Run A** failed its success rule: recall 96.8% and projected reading 15.0% of records. At the secondary cut-off of 30, recall was 96.0% (242 of 252), specificity 75.2% and projected reading 12.9%. With corrected scoring (post hoc) recall at 25 was 99.2% and projected reading 15.6%, so the 3% limit was still missed.

**Run B** met its success rule (recall 97.8%; about 30 reads per 1,000 records, or 10 minutes at 20 seconds, 15 at 30 and 30 at 60); the 99% goal was not met. Across reviews the median was 30 reads (interquartile range 22 to 33, maximum 63). Corrected (post hoc): median 26, maximum 54.

**Run C** failed its success rule: with a record excluded only if both prompts excluded it, recall was 92.7% (13 missed), specificity 97.8%, about 42 reads per 1,000. Nine of the misses with prompt 1 came from one Cochrane review and were not trials of its intervention, which points to errors in our matching of study labels. After the fact, recall with prompt 1 was 97.1% (133 of 137) on included studies taken from PMC tables and 73.8% (31 of 42) on those matched from Cochrane labels.

**Run D** came closest to the goal: recall 99.1%, but the lower interval limit of 97.3% does not support recall of 99% or more. There were about 32 reads per 1,000 (3.2%), and 88% of reviews reached 95% recall, against a requirement of 95%. The three misses were reports from the POINT trial of clopidogrel and aspirin (PMID 29766750), a follow-up of the New Nordic Diet (PMID 24664189) and an interval-training trial in sedentary older people (PMID 29963733).

**Run E.** On the authors' own searches specificity fell to 84.4%, or about 175 reads per 1,000 records. Projected reading at 20 seconds per record ranged from 10 to 180 minutes (median 70) and fitted within one hour for three of seven reviews (two at 30 seconds) (Figure 3).

### Pooled estimates

The protocol for run D named one pooled estimate: its results with the "strictly verified" included studies of runs B and C (prompt 1). The script for this pooled set matched scores on review and PMID, so the fault described above does not affect it. It was 740 of 754 (98.1%; Wilson 96.9% to 98.9%). Its earlier part had been assembled after the results of runs B and C were seen: about 85 studies matched from Cochrane labels were retained and 12 others removed by a matching rule added then. It also ignores clustering within reviews.

Further pooling was post hoc, and the runs share some reviews and studies. Pooling every included study in runs B (corrected), C (prompt 1), D and E gave 825 of 849 (97.2%; Wilson 95.8% to 98.1%; bootstrap over 72 reviews 94.7% to 98.9%); with run B as recorded it was 824 of 849 (97.1%; Wilson 95.7% to 98.0%). Restricting the corrected set to included studies from PMC reviews gave 741 of 752 (98.5%; Wilson 97.4% to 99.2%; bootstrap over 65 reviews 97.5% to 99.4%). This restriction removes the label source that performed worst and was chosen after seeing that. The 849 included-study entries are not 849 different studies: 86 entries sit on records that appear in more than one review or run (729 distinct PubMed records). Counting each record once, 705 of 729 were kept (96.7%; Wilson 95.1% to 97.8%); every record missed in one review was missed in all reviews in which it appeared.

### Characteristics of the reviews and records

Table 2 gives the main features of the reviews and pools in each run (post hoc description, calculated from the stored files).

**Table 2.** Reviews and record pools by run. Includes per review and records per review are medians (range). Cochrane reviews are those with study labels matched by author and year; the others are PMC articles with PMIDs in a table.

| Run | Reviews (Cochrane / PMC) | Records | Distinct PMIDs | Included | Included per review | Records per review |
|---|---|---|---|---|---|---|
| A | 24 (4 / 20) | 1,034 | 760 | 252 | 9 (5 to 20) | 30 (10 to 80) |
| B | 24 (4 / 20) | 2,682 | 2,582 | 267 | 9 (5 to 33) | 112 (87 to 130) |
| C | 20 (3 / 17) | 2,328 | 2,309 | 179 | 7 (5 to 30) | 117 (95 to 142) |
| D | 25 (0 / 25) | 2,853 | 2,833 | 320 | 9 (5 to 40) | 116 (92 to 137) |
| E | 7 (0 / 7) | 1,004 | 1,002 | 83 | 7 (5 to 40) | 151 (103 to 170) |

Clinical topic, population, intervention and publication year of the reviews were not tabulated.

### A conventional model and added rules

The word-feature and embedding model missed none of 267 included studies on the held-back reviews but excluded only 2 of 9,942 records, so it saved no work. Table 3 lists the main further attempts; their protocols are in the repository, and most of their figures are taken from project records without recalculation.

**Table 3.** Further tests of ways to reduce human reading. Letters are the project's protocol labels and have no other meaning. "Share" is the share of records left for a person.

| Label | What was tried | Result |
|---|---|---|
| H | Two prompts plus an adjudicating model, real-search pools | Failed: recall 96.7%, share 5.6% |
| I | Revised version of H on new pools | Failed: recall 94.0%, share 2.6% |
| N | Trial registry as a screening source | Failed: 69 of 96 registered included trials retrieved |
| U | Exclude only if both prompts score below 25; 14 new drug reviews, AI-written searches | 152 of 155 kept (98.1%); 99% not shown; share about 32% of search hits |
| W, X, Y | A stronger model (Claude Opus) as third reviewer on borderline records, with extra evidence or the review's full criteria | All failed the rule of no further included study lost |
| AA | Read in score order, stop after 75 records in a row without an include; 6 reviews | 67 of 67 found; share 39.7% (target 10% or less) |
| AB | The same rule on 4 large searches (underpowered by its own rule) | Recall 62.5% at a 2.3% share: unsafe |
| AC | Active learning on top of the scores | Failed |
| AD | Use a previous review's list to narrow the search | Failed: 58.2% of includes recoverable |
| AL | Third reviewer with registry or full-text evidence, on two further pools | Failed: 3 of 99 included studies lost, none allowed |

AI, artificial intelligence.

**The third-reviewer test failed.** The third reviewer scored 258 records, excluded 95 of them and lost 3 of the 99 included studies (none of the three was flagged in advance as unusable in a meta-analysis). It was not adopted. Other development tests did not produce a rule that met the goal.

### Heart reviews from an outside data set

**Table 4.** Two random samples of 40 Cochrane heart reviews, scored with the first prompt at the fixed cut-off. Records kept, out of the number in each group.

| Sample | Records | Included studies | Excluded by the authors after full text | Other cited records |
|---|---|---|---|---|
| First | 1,744 | 175 of 177 (98.9%) | 271 of 676 (40.1%) | 32 of 891 (3.6%) |
| Second | 1,740 | 155 of 158 (98.1%) | 297 of 598 (49.7%) | 70 of 984 (7.1%) |
| Both | 3,484 | 330 of 335 (98.5%) | 568 of 1,274 (44.6%) | 102 of 1,875 (5.4%) |

The pooled share of included studies kept was 98.5% (bootstrap over reviews 97.0% to 99.7%). This met the protocol's 98% bar as a point estimate only; the second sample alone was close to 98%, and the goal of 99% was not reached. The review authors had passed the full-text exclusions at screening, so the screener was much stricter than they were; whether rightly is not known. These reviews are public and may have been in the model's training data. In the first sample, at least 17 records had an abstract belonging to another study. The comparison with the paper's 96.9% is not head to head.

### Two smaller outside checks

On the 403 records of a separate GLP-1 receptor agonist cardiovascular outcome trial search, all 9 labelled primary reports were kept (95% interval 70.1% to 100%) and 130 records were kept in all. On 10 recent topic meta-analyses (1,060 records), 115 of 116 included studies were kept and 126 records were kept in all.

## Discussion

The screener did not reach its goal. Under the protocols, a point estimate of 99% or more was seen only in run D (and, post hoc, in run A after correction); no run had a lower interval limit near 99%, run C fell to about 92%, pooled estimates were about 97% to 98%, and the two heart samples gave 98.9% and 98.1%. A third reviewer added to reduce reading lost included studies. The share of reading depended mainly on the record pool: about 3% on broad sample pools that are easy to separate, 15% on narrow topic pools and about 17% on the authors' real searches. The real-search result is the most relevant to practice.

These figures should not be set directly against published human or software performance [1,2,5,7,10]: the reviews, record pools, reference standards and cut-offs differ.

Three lessons may be useful to others testing language models as screeners. First, report the record pool: the same cut-off gave specificity from 70% to 99%. Second, check the scoring code with records shared between reviews; correcting our fault changed 8 misses to 2 in one run, and such a fault could in principle also flatter a result. Third, agents running a language model may label records in bulk or read shortened text unless the output is checked for it.

### Limitations

- The reference standard is the review's included list, built by program. It has matching errors, and unlisted eligible trials count as false positives.
- Recall is conditional on records that reached the pool; losses at the search step are not counted. In run U (Table 3) the AI-written searches retrieved as little as 18% of a review's trials.
- The criteria text came from review abstracts written after the reviews were done. It is not what a team would have at the start of screening, and in 17 reviews it included some results.
- The reviews are published and may be in the model's training data.
- Held-back reviews were few (24, in 13 clusters), used twice, and short of the 30 required.
- Runs cannot be repeated exactly: the model was used through an agent program without fixed settings, and it may change or be withdrawn.
- No human screener was compared on the same records, and reading time was assumed.
- One misses-only check by a single reader is recorded in the project; it is not used here because it was not designed to measure accuracy.
- The correction of runs A and B is post hoc, as are all pooled estimates except the one named for run D.
- Characteristics of the reviews are only partly tabulated (Table 2): topic, population, intervention and year are not.
- Pooled counts share studies between runs (729 distinct records among 849 entries), so pooled intervals are optimistic.
- Specificity at 99% recall, named in protocol A, was not computed.
- Some counts in Table 3 and the outside heart sets were taken from the project's saved reports and records, not recalculated from screening outputs.

### Implications

The screener should not exclude records without a person checking them, and the evidence does not support using it as the only screener. A fair next test (a new study, not reported here) would fix the criteria text from review protocols, use complete real search results from new reviews with dual human decisions as the reference, register the protocol outside the authors' own repository, and plan enough included studies (at least 381 with no misses, for the lower Wilson 95% limit to reach 99%).

## Abbreviations

AI, artificial intelligence; CI, confidence interval; PMC, PubMed Central; PMID, PubMed identifier; STARD, Standards for Reporting of Diagnostic Accuracy Studies.

## Declarations

**Author contributions (CRediT):** Mahmood Ahmad: conceptualization, methodology, software, investigation, data curation, formal analysis, writing (original draft), writing (review and editing) [OWNER TO CONFIRM].

**Funding:** [OWNER TO CONFIRM: funding, or "No specific funding was received."]

**Competing interests:** The author is an editor of the journal to which this paper is submitted. The paper must be handled by an independent editor, with outside peer review, and the author must take no part in editorial decisions about it. The author developed the software evaluated here. [OWNER TO CONFIRM, including any other interests.]

**Ethics:** The study used published bibliographic records and published review reports. No people were studied and no patient data were used; we did not seek ethics committee approval [OWNER TO CONFIRM].

**Data availability:** The stored model outputs, record pools and answer files of runs A to E are not in the public repository, partly because they contain abstract text. The results of the third-reviewer test were not public when this was written [OWNER TO CONFIRM: publish them before submission]. [OWNER TO CONFIRM: deposit identifiers, labels, scores and reasons, without abstract text, in a public archive before publication.] The outside heart test set is available under CC BY 4.0 [16].

**Code availability:** https://github.com/mahmood726-cyber/synthesis-screener (MIT licence; public commit 1bb3e23 at the time of writing; no tagged release or archive DOI yet) [OWNER TO CONFIRM: tag a release and archive it]. The package and folder are named "cardiotitan", the project's former name. The public scripts key scores on review and record. They read stored model outputs that are not public; the repository's report files give the figures as obtained under the protocols. Software: Python 3.13.13, scikit-learn 1.9.0, LightGBM 4.7.0, pandas 2.3.3, NumPy 2.4.6, SciPy 1.17.1.

**Reporting guideline:** STARD 2015 (adapted; Appendix 1). The TRIPOD-LLM checklist was not completed.

**Use of AI:** A large language model (Claude) is the screener evaluated here. AI systems (Claude, through Claude Code) also assisted in building the software, writing the protocols and analysing results, according to the project records. Claude assisted in drafting this manuscript, including finding the scoring fault described, and carried out an internal pre-submission review and revision; because the screener tested is also a Claude model, this is not independent peer review. The author is responsible for the content [OWNER TO CONFIRM that they have checked it].

## Figure legends and figures

![Flow diagram: published meta-analyses are split into development reviews, 24 held-back reviews (runs A and B) and never-screened reviews (runs C, D and E). Every record is scored and excluded below 25. The goal of 99% recall with at most 3% human reading was not met.](figures/figure1_design.png)

**Figure 1.** Study design. Runs A and B used the same 24 held-back reviews. The cut-off was fixed on development reviews before runs A to E.

![Dot and interval plot of recall by run, as obtained under each protocol: run A 96.8%, run B 97.8%, run C 91.6% and 92.7%, run D 99.1%, run E 98.8%, heart samples 98.9% and 98.1%. Diamonds show higher post hoc corrected figures for runs A (99.2%) and B (98.1%). A dashed line marks 99%; every interval extends below it or does not reach it.](figures/figure2_recall.png)

**Figure 2.** Share of included studies kept at the fixed cut-off, with Wilson 95% intervals. Circles and intervals are the results as obtained under the protocols; diamonds are the post hoc corrected figures for runs A and B. The dashed line is the 99% goal. Intervals ignore clustering within reviews.

![Horizontal bar chart of projected human reading time for seven real searches of 256 to 8,369 records: 10, 33, 57, 70, 131, 154 and 180 minutes. Three are under the one-hour line.](figures/figure3_reading_time.png)

**Figure 3.** Projected human reading time for each of the seven real searches in run E, at an assumed 20 seconds per record, ordered by number of search hits. Times were not measured.

## References

1. Gartlehner G, Affengruber L, Titscher V, Noel-Storr A, Dooley G, Ballarini N, et al. Single-reviewer abstract screening missed 13 percent of relevant studies: a crowd-based, randomized controlled trial. J Clin Epidemiol. 2020;121:20-28. doi:10.1016/j.jclinepi.2020.01.005. PMID: 31972274.
2. Waffenschmidt S, Knelangen M, Sieben W, Bühn S, Pieper D. Single screening versus conventional double screening for study selection in systematic reviews: a methodological systematic review. BMC Med Res Methodol. 2019;19:132. doi:10.1186/s12874-019-0782-0. PMID: 31253092.
3. Cohen AM, Hersh WR, Peterson K, Yen PY. Reducing workload in systematic review preparation using automated citation classification. J Am Med Inform Assoc. 2006;13:206-219. doi:10.1197/jamia.M1929. PMID: 16357352.
4. O'Mara-Eves A, Thomas J, McNaught J, Miwa M, Ananiadou S. Using text mining for study identification in systematic reviews: a systematic review of current approaches. Syst Rev. 2015;4:5. doi:10.1186/2046-4053-4-5. PMID: 25588314.
5. Thomas J, McDonald S, Noel-Storr A, Shemilt I, Elliott J, Mavergames C, et al. Machine learning reduced workload with minimal risk of missing studies: development and evaluation of a randomized controlled trial classifier for Cochrane Reviews. J Clin Epidemiol. 2021;133:140-151. doi:10.1016/j.jclinepi.2020.11.003. PMID: 33171275.
6. Marshall IJ, Noel-Storr A, Kuiper J, Thomas J, Wallace BC. Machine learning for identifying randomized controlled trials: an evaluation and practitioner's guide. Res Synth Methods. 2018;9:602-614. doi:10.1002/jrsm.1287. PMID: 29314757.
7. Tran VT, Gartlehner G, Yaacoub S, Boutron I, Schwingshackl L, Stadelmaier J, et al. Sensitivity and specificity of using GPT-3.5 Turbo models for title and abstract screening in systematic reviews and meta-analyses. Ann Intern Med. 2024;177:791-799. doi:10.7326/M23-3389. PMID: 38768452.
8. Guo E, Gupta M, Deng J, Park YJ, Paget M, Naugler C. Automated paper screening for clinical reviews using large language models: data analysis study. J Med Internet Res. 2024;26:e48996. doi:10.2196/48996. PMID: 38214966.
9. Delgado-Chaves FM, Jennings MJ, Atalaia A, Wolff J, Horvath R, Mamdouh ZM, et al. Transforming literature screening: the emerging role of large language models in systematic reviews. Proc Natl Acad Sci U S A. 2025;122:e2411962122. doi:10.1073/pnas.2411962122. PMID: 39761403.
10. Pitre T, Zeraatkar D, Granton J, Busse J, Rochwerg B, Guyatt G. A biomedical BERT ensemble (TITAN-SR) outperformed active-learning and large language model chatbots for systematic review title and abstract screening: development and external validation. J Clin Epidemiol. 2026;200:112514. doi:10.1016/j.jclinepi.2026.112514. PMID: 42767575.
11. Flemyng E, Noel-Storr A, Macura B, Gartlehner G, Thomas J, Meerpohl JJ, et al. Position statement on artificial intelligence (AI) use in evidence synthesis across Cochrane, the Campbell Collaboration, JBI and the Collaboration for Environmental Evidence 2025. Environ Evid. 2025;14:20. doi:10.1186/s13750-025-00374-5. PMID: 41174758.
12. Bossuyt PM, Reitsma JB, Bruns DE, Gatsonis CA, Glasziou PP, Irwig L, et al. STARD 2015: an updated list of essential items for reporting diagnostic accuracy studies. BMJ. 2015;351:h5527. doi:10.1136/bmj.h5527. PMID: 26511519.
13. Wilson EB. Probable inference, the law of succession, and statistical inference. J Am Stat Assoc. 1927;22:209-212. doi:10.1080/01621459.1927.10502953.
14. Jin Q, Kim W, Chen Q, Comeau DC, Yeganova L, Wilbur WJ, et al. MedCPT: contrastive pre-trained transformers with large-scale PubMed search logs for zero-shot biomedical information retrieval. Bioinformatics. 2023;39:btad651. doi:10.1093/bioinformatics/btad651. PMID: 37930897.
15. Chan GCK, He E, Leung J, Verspoor K. A comprehensive systematic review dataset is a rich resource for training and evaluation of AI systems for title and abstract screening. Res Synth Methods. 2025;16:308-322. doi:10.1017/rsm.2025.1. PMID: 41626972.
16. Chan G, He E, Leung J, Verspoor K. Title and abstract screening data for systematic review [data set]. Mendeley Data; 2024. doi:10.17632/7sgmg89zb6.1.

## Appendix 1. STARD 2015 checklist, adapted

The "participants" of a diagnostic study are here bibliographic records; the "target condition" is eligibility for the review.

**Table A1.** STARD 2015 checklist, adapted: item number, topic, and where each item is reported or why it is not.

| Item | Topic | Where reported, or why not |
|---|---|---|
| 1 | Identified as an accuracy study | Title, Abstract |
| 2 | Structured abstract | Abstract |
| 3 | Background and intended use | Introduction |
| 4 | Objectives and hypotheses | Introduction (goal) |
| 5 | Data collection planned before or after | Methods, Design: retrospective |
| 6 | Eligibility criteria | Methods, Reviews and record pools |
| 7 | How eligible records were identified | Methods, Record pools |
| 8 | Where and when | PubMed and PMC, December 2026 [OWNER TO CONFIRM: retrieval dates] |
| 9 | Consecutive, random or convenience | Methods: reviews by automated rules; records randomly sampled |
| 10a | Index test | Methods, The screener; prompts in repository |
| 10b | Reference standard | Methods, Reviews and the reference standard |
| 11 | Reason for the reference standard | Available published decisions; limits in Discussion |
| 12a | Cut-off for the index test | Fixed at 25 on development reviews |
| 12b | Cut-off for the reference standard | Not applicable |
| 13a | Was the reference standard available to the index test | Labels withheld; access not technically prevented; some results text and training exposure possible |
| 13b | Was the index test available to the reference standard | No: reviews were published before screening |
| 14 | Methods for estimates | Methods, Measures and analysis |
| 15 | Indeterminate results | None: every record received a score |
| 16 | Missing data | Records without abstracts judged from the title |
| 17 | Pre-specified and exploratory analyses | Protocol results given first; correction and further pooling marked post hoc |
| 18 | Intended sample size | Goal required 30 reviews and 500 included studies on held-back reviews; not reached |
| 19 | Flow | Figure 1, Tables 1 and 4 |
| 20 | Baseline characteristics | Table 2 (counts and source only; clinical features not tabulated, a gap) |
| 21a | Spectrum of eligible records | Table 2 (partial; severity-type features not applicable) |
| 21b | Spectrum of other records | Pool construction described in Methods |
| 22 | Time between tests | Not applicable |
| 23 | Cross-tabulation | Table 1; per review for runs A and B (registered and corrected) in Appendix 2 |
| 24 | Accuracy and precision | Tables 1 and 4 |
| 25 | Adverse events | Not applicable |
| 26 | Limitations | Discussion |
| 27 | Implications for practice | Discussion |
| 28 | Registration | Not registered externally; protocols committed in the repository |
| 29 | Protocol access | Repository, docs folder |
| 30 | Funding | Declarations |

## Appendix 2. Held-back reviews, counts for runs A and B

Registered counts are those saved by the project's own reports under the protocols (matching by PMID alone); corrected counts are post hoc (matching by review and PMID, recalculated here). Each is summed in Table 1.

Identifiers beginning CD are Cochrane reviews; those beginning PMC are PubMed Central articles.

**Table A2.** Counts for runs A and B in each held-back review: included records kept and other records excluded, each out of the number of such records. Reg., registered; corr., corrected (post hoc).

| Review | A reg.: included kept | A reg.: others excluded | A corr.: included kept | A corr.: others excluded | B reg.: included kept | B reg.: others excluded | B corr.: included kept | B corr.: others excluded |
|---|---|---|---|---|---|---|---|---|
| CD003331_pub6 | 20/20 | 26/60 | 20/20 | 26/60 | 32/33 | 96/97 | 32/33 | 96/97 |
| CD009752_pub3 | 5/5 | 3/6 | 5/5 | 3/6 | 5/5 | 113/115 | 5/5 | 113/115 |
| CD011197_pub3 | 8/9 | 3/13 | 8/9 | 2/13 | 8/9 | 105/105 | 8/9 | 105/105 |
| CD014808_pub2 | 8/8 | 0/3 | 8/8 | 0/3 | 8/8 | 79/79 | 8/8 | 79/79 |
| PMC12550003 | 6/6 | 4/8 | 6/6 | 4/8 | 6/6 | 108/108 | 6/6 | 108/108 |
| PMC12604377 | 18/20 | 6/13 | 20/20 | 1/13 | 18/20 | 101/101 | 18/20 | 101/101 |
| PMC12604903 | 10/11 | 2/15 | 11/11 | 4/15 | 11/11 | 109/109 | 11/11 | 109/109 |
| PMC12663531 | 9/10 | 6/10 | 10/10 | 6/10 | 9/10 | 110/110 | 10/10 | 110/110 |
| PMC12751766 | 11/12 | 3/14 | 11/12 | 2/14 | 11/12 | 98/99 | 11/12 | 98/99 |
| PMC12849425 | 9/9 | 52/60 | 9/9 | 52/60 | 9/9 | 101/102 | 9/9 | 101/102 |
| PMC13033078 | 5/5 | 6/11 | 5/5 | 5/11 | 5/5 | 99/99 | 5/5 | 99/99 |
| PMC13056668 | 7/7 | 2/3 | 7/7 | 2/3 | 7/7 | 118/119 | 7/7 | 118/119 |
| PMC13134098 | 10/10 | 58/60 | 10/10 | 58/60 | 10/10 | 91/91 | 10/10 | 91/91 |
| PMC13209865 | 9/9 | 60/60 | 9/9 | 60/60 | 9/9 | 95/96 | 9/9 | 95/96 |
| PMC13276276 | 6/6 | 46/60 | 6/6 | 46/60 | 6/6 | 101/102 | 6/6 | 102/102 |
| PMC13374707 | 14/14 | 49/60 | 14/14 | 49/60 | 14/14 | 86/87 | 14/14 | 86/87 |
| PMC13418259 | 9/9 | 60/60 | 9/9 | 60/60 | 9/9 | 85/85 | 9/9 | 85/85 |
| PMC13487462 | 4/5 | 51/60 | 5/5 | 52/60 | 5/5 | 115/117 | 5/5 | 115/117 |
| PMC13511761 | 20/20 | 19/60 | 20/20 | 19/60 | 22/22 | 92/96 | 22/22 | 93/96 |
| PMC13570228 | 8/8 | 9/15 | 8/8 | 9/15 | 8/8 | 88/91 | 8/8 | 88/91 |
| PMC13574621 | 17/17 | 21/60 | 17/17 | 11/60 | 17/17 | 100/103 | 17/17 | 100/103 |
| PMC13718292 | 5/5 | 2/10 | 5/5 | 2/10 | 5/5 | 121/121 | 5/5 | 121/121 |
| PMC13760232 | 13/14 | 56/60 | 14/14 | 54/60 | 14/14 | 92/92 | 14/14 | 92/92 |
| PMC13762694 | 13/13 | 0/1 | 13/13 | 0/1 | 13/13 | 90/91 | 13/13 | 90/91 |
