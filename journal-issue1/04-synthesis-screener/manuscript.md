# Title and abstract screening of cardiovascular trial reports with a large language model: a prototype that did not reach its accuracy goal

**Article type:** Research methods.

**Author:** Mahmood Ahmad [OWNER TO CONFIRM: full author list and order]

**Affiliations:** Royal Free Hospital, London, United Kingdom; Tahir Heart Institute, Rabwah, Pakistan [OWNER TO CONFIRM]

**ORCID:** [OWNER TO CONFIRM: 0000-0001-9107-3704 or 0009-0003-7781-4478]

**Correspondence:** [OWNER TO CONFIRM: name and e-mail address to publish]

**Keywords:** Systematic Reviews as Topic; Randomized Controlled Trials as Topic; Cardiovascular Diseases; Large Language Models; Natural Language Processing; Sensitivity and Specificity

## Abstract

**Background:** We tried to build a screener for cardiovascular randomised trials that keeps at least 99% of a review's included studies (recall) while people read at most 3% of records.

**Methods:** A large language model (Claude Sonnet) scored each record from 0 to 100 against the review's title and methods text; records scoring below 25 were excluded. The reference standard was each published review's included studies that PubMed labels as trials. The primary estimand was recall at the cut-off of 25 in five runs (A to E), each with a written protocol committed before screening (registered results). Corrections, pooled estimates and later tests were post hoc. The runs used 24 held-back reviews with small (run A) and larger (B) samples of records, 20 and 25 new reviews (C, D), and seven review authors' own searches (E).

**Results:** In the registered runs, recall was 96.8% (244 of 252) in run A, 97.8% (261 of 267) in B, 91.6% (164 of 179) in C, 99.1% (317 of 320) in D and 98.8% (82 of 83) in E. No interval reached 99% at its lower limit. Five of the seven reviews in E had been screened before; on the other two, recall was 92.3% (12 of 13). Specificity was 69.6% in A, 98.0% to 99.1% in B to D and 84.4% in E. Post hoc, a scoring error in A and B was corrected; corrected recall was 99.2% and 98.1%. On 24 further new reviews, recall with the first prompt was 88.6% (225 of 254), and 98.8% (251 of 254; specificity 61.1%) when a record was excluded only if both of two prompts rejected it. On 80 Cochrane heart reviews with fuller criteria, recall was 98.5% (330 of 335).

**Conclusions:** The aim was not met. This research prototype has not been shown to keep 99% of included studies and should not replace human screening. Reference lists and misses were not hand-checked, and the model may have seen these reviews in training.

**Registration and funding:** Not registered externally; protocols were committed to the authors' own repository. Funding: [OWNER TO CONFIRM].

## Introduction

A single human reviewer screening abstracts misses relevant studies. In a randomised crowd study, single screening had a sensitivity of 86.6% and dual screening 97.5% [1]. A methodological review found a median of 5% of studies missed by single screeners, with a range of 0% to 58% [2]. Automation has been studied for two decades [3,4]. Classifiers that recognise randomised trials can remove much of the work at high recall [5,6], but they do not judge whether a trial answers a particular review question.

Large language models can be given a review's eligibility criteria in ordinary language. Reported performance varies with the model, prompt and review. With GPT-3.5 Turbo on five reviews, a sensitivity-oriented rule reached 94.6% to 99.8% sensitivity at 2.2% to 46.6% specificity [7]; other studies report lower sensitivity for included papers [8] or large differences between models and criteria [9]. A purpose-trained encoder ensemble, TITAN-SR, has been reported to reach a median specificity of 90.2% at 99% recall on 3,434 test reviews; its developers declare a commercial interest [10]. A joint position statement of four evidence-synthesis organisations asks that artificial intelligence (AI) be used with human oversight, shown not to compromise rigour, and reported transparently [11].

Larger evaluations than ours have been published. Prompt templates applied with GPT-4 to 48,425 citations from 10 reviews reached a weighted sensitivity of 97.7% and specificity of 85.2% at abstract screening [12]. Six models, including a Claude model, were tested on 23 Cochrane reviews with replicated searches of 119,695 records; sensitivity of the best model and prompt combinations ranged from 0.756 to 1.000 and precision from 0.004 to 0.096 [13]. In six thoracic surgery meta-analyses, screening with two models, one of them Claude, and a third to settle disagreements had a pooled title and abstract sensitivity of 0.73 before the prompts were revised after error analysis [14]. A comparison on three benchmark data sets also included a Claude model [15]. A systematic review of 63 studies found a median agreement with human reviewers on included records (analogous to sensitivity) of 0.92 at title and abstract screening [16]. A PubMed search on 22 December 2026 (Methods, Literature search) found no study that measured the recall of a language-model screener against the included-study lists of cardiovascular reviews; we do not claim to be first, and the search covered PubMed only. What this study adds is narrow: an evaluation of one model on cardiovascular reviews, partly on the review authors' own searches, with the faults found in the evaluation.

Our goal, fixed before model testing, was a screener for cardiovascular randomised trials, using PubMed and trial registers only, with recall of at least 99% (pooled and averaged over reviews), at least 95% of reviews reaching 95% recall, and at most 3% of records read by a person, on at least 30 held-back reviews and 500 included studies [OWNER TO CONFIRM: an earlier statement of the goal gave the human share as 1% to 3%; 3% is used here].

The intended use is as a first pass: the model excludes clear non-matches and a person reads everything it keeps. It was not tested as a replacement for full-text screening. Later runs also used a practical aim of no more than one hour of reading.

## Methods

### Design

This is a retrospective study of screening accuracy using published reviews. Figure 1 shows the design of runs A to E. The index test is the model's decision; the reference standard is inclusion of the study in the published review. The STARD 2015 checklist [17], adapted to a screening tool, is in Appendix 1. AI systems (Claude, through Claude Code) were also used to write the search and analysis code, write the run protocols, write the searches for the later new reviews and analyse the results, under the author's direction.

### Literature search

For context and novelty we searched PubMed on 22 December 2026 with three strategies; the full strings, hit counts and PMIDs read are in results/literature_search.md. Strategy 1 (language-model terms, screening, systematic review and cardiovascular terms in the title or abstract) returned 4 records. Strategy 2 (language-model terms and abstract screening, no topic restriction) returned 80, of which the 40 ranked highest by relevance were listed and 6 were already cited here; the other 34 listed and the remaining 40 hits were not read. Strategy 3 (language-model terms, screening, sensitivity or recall, and cardiovascular terms) returned 7. One AI assistant read the title and abstract of the 10 distinct records from strategies 1 and 3; no person checked this reading. Three described a language model used as an assistant in a cardiovascular systematic review or screening workflow (PMIDs 39056432, 40939020, 41406368) without reporting, in the abstract, a screening recall against a review's included-study list; the other seven concerned other topics.

### Reviews and the reference standard

Reviews were cardiovascular meta-analyses from two sources: Cochrane reviews whose included-study labels (author and year) we matched to PubMed records by program, and open-access articles in PubMed Central (PMC) whose tables cite the included studies with PubMed identifiers (PMIDs). Topics were selected by automated rules, and some sit at the edge of cardiology (for example, diet or exercise in older people). For runs D and E only studies cited in a table of characteristics of included studies were counted as included.

Before any model was run, reviews were assigned to development, validation or held-back ("sealed") groups by a hash of an identifier for each cluster of reviews that shared trials.

Not every study that a review included could be counted. The rule depended on PubMed publication types (labels that PubMed gives each record):

- **Runs A to C:** records of non-trial types (for example reviews, editorials and letters) were removed from the record universe, which came from a PubMed search for cardiovascular records labelled randomised controlled trial or controlled clinical trial. An included study had to be in that universe.
- **Run D:** an included study had to be cited in the characteristics table, carry one of five trial labels (randomised controlled trial, controlled clinical trial, clinical trial, pragmatic clinical trial or equivalence trial) and no non-trial type. Of 383 table-cited PMIDs in the 25 reviews, 320 were counted; 10 were dropped as non-trial types, 49 for lack of a trial label and 4 for other reasons.
- **Run E:** the same rule, and the study also had to be retrieved by the search (at most 40 per review). Of 148 table-cited PMIDs in the seven reviews, 83 were counted; 1 was a non-trial type, 45 had no trial label and 19 others were not retrieved or fell outside the cap.

Recall is therefore conditional on these rules. Studies without a trial label may be harder to recognise (for example secondary reports, or recent papers not yet indexed), so recall may be overstated. The dropped records were not scored.

### Record pools

- **Run A (narrow topic pools):** 24 held-back reviews; up to 20 included studies and up to 60 randomly drawn topic records per review; 1,034 records (760 different PMIDs), 252 included.
- **Run B (broad search-like pools):** the same 24 reviews; a broad PubMed search (subject headings joined with OR, plus a trial filter) sampled to at most 150 records; included studies were guaranteed to be present; 2,682 records, 267 included. This was a second look at the same reviews.
- **Run C (new reviews, two prompts):** 20 reviews never screened before; 2,328 records, 179 included.
- **Run D (new reviews, table-checked):** 25 PMC meta-analyses never screened before; 2,853 records, 320 included.
- **Run E (authors' own searches):** seven PMC meta-analyses that printed a PubMed strategy which could be extracted, returned 100 to 20,000 records and retrieved at least 60% of the table-listed trials; included studies retrieved by the search (cap 40) plus a random sample of other hits (up to 200 records per review in total). PMIDs cited in the review's table of included studies were not sampled as other hits, and sampled records of non-trial types (such as reviews, editorials and letters) or that could not be retrieved were then removed, 30.1% of the sample (15.5% to 50.8% by review); 1,004 records, 83 included. These reviews were not all new: the script's option to exclude reviews used before was not applied. Five of the seven had been screened earlier (one in the development runs, one in runs A and B, one in run C and two in run D); only two had not. The run E protocol noted that some had been screened before. Run E is therefore not a test on unused reviews.

In runs B to D, records of non-trial types were likewise removed from the sampled non-included records (27.5%, 23.8% and 26.2% of those sampled, including any that could not be retrieved). Specificity and reading figures for runs B to E therefore describe searches already filtered by publication type. All PubMed searches in runs B to E were limited to dates up to one year after the latest included trial, which uses knowledge of the included list.

Records not listed as included were counted as excluded. Some of them are probably eligible, so specificity is likely to be underestimated.

### The screener

The model was Claude Sonnet (model identifier claude-sonnet-5-5), run as agents inside the Claude Code program in December 2026. It was not called through a fixed programming interface, so temperature and other sampling settings were not controlled and runs cannot be repeated exactly. Each agent received batches of records (title and abstract) and the criteria text: the review's title and its own abstract, cut at 2,200 characters, from which the builder was meant to remove results and conclusions. It did so incompletely. In runs A and B the step that removes sentences reporting effect sizes had not yet been added, and in 17 of 24 reviews the text still contained some results. Many abstracts have no headed sections, and in later runs findings or conclusions of the review were still present: by one post hoc reading made with an AI assistant and not checked by a person, in 6 of 20 reviews in run C, 8 of 25 in run D and 6 of 7 in run E. Review authors' full eligibility criteria were not otherwise used in runs A to E; a few reviews' abstracts in runs A to C contained them. Publication year was not given.

The model returned a score from 0 to 100 (its judgement of the chance a careful screener would pass the record to full text) and a short reason. The prompt (version 1) told it that missing a relevant study is far worse than passing an irrelevant one. A second, more inclusive prompt (version 3) was added in run C. Both prompts are in the repository. The cut-off (exclude below 25) was chosen on eight development reviews (586 records, 103 included) and then fixed.

In the agent logs, every screening agent identified for runs A to E, the heart samples and the later new reviews recorded claude-sonnet-5-5 and no other model.

Agents were given files without labels and were told not to open the answer file. Access was not technically prevented. In the agent transcripts that exist, no tool call read an answer file.

### Protocols written in advance

Each run had a written protocol, committed to the version-control history before its first screening agent started. These are not external registrations. The public repository was created after runs A and B had started, so a reader can check the order of those two only from the commit history supplied by the author. The dates written inside the files for runs A to E are one day later than the commit timestamps [OWNER TO CONFIRM: reason]. The success rules were: run A, pooled recall of at least 99% and at most 3% of records read; run B, pooled recall of at least 97% and at most 60 minutes of reading (at 20 seconds a record) for a 1,000-record search; run C, recall of at least 99% when a record is excluded only if both prompts exclude it, and at most 60 minutes; run D, no goal claimed in advance, the question being whether the lower interval limit supported 99% recall; run E, no pass mark. The sequence was adaptive: each protocol was written after the results of the earlier runs, with its own success rule and its own rule for which studies counted, so the runs are not repetitions of one test. "Registered" below means the result as obtained under these protocols.

### Measures and analysis

Recall (sensitivity) is the share of included studies kept; specificity is the share of other records excluded. We give Wilson 95% intervals [18]; they ignore clustering of studies within reviews and so are too narrow. For pooled estimates we also give a bootstrap interval that resamples whole reviews. For run B and later broad pools, reading per 1,000-record search was projected assuming 2% of records are includes plus a 0.2% audit of exclusions. For run A it was projected to each review's full pool size. For run E the sample pass rate was applied to each search's actual number of hits. Time per record (20 seconds) is an assumption; no person was timed.

### Correction to the scoring of runs A and B (post hoc)

While preparing this report we found that the scoring scripts for runs A and B matched model scores to records by PMID alone. When the same record appeared in more than one review, the score from the later batch overwrote the earlier one, although each had been judged against different criteria. We re-scored both runs matching on review and PMID together, using the stored model outputs; nothing was screened again. In every batch the criteria title agreed with the review to which the corrected scoring assigns it. The figures obtained under the protocols, with the faulty matching, remain the registered results and are given first; the corrected figures are given beside them. The correction was made after the results were known and improves recall, moving run A from below to above 99%; we therefore treat it as post hoc. The development scoring script used the same matching. We re-checked the cut-off on the three stored development runs (eight reviews, 586 records, 103 included, screened twice; four reviews, 1,434 records, 50 included): matching on review and PMID changed no count of missed included studies at any cut-off from 15 to 40, and specificity by at most 0.001. In those runs no record was shared by two of the eight reviews and three were shared in the four-review run, so the fault could hardly act there. The choice of 25 is therefore not altered by the fault; the rule that led to 25 is not recorded in a separate protocol.

### Other departures from protocol

- Run A: the agent screening ten batches reported reading shortened abstracts. Before any score was examined, those batches were screened again; the second set is used. The addendum required both to be reported: with the first, shortened-abstract outputs, recorded recall was 97.2% (245 of 252) and specificity 70.3%. In the set used, two of 35 batches had an identical score and reason for more than 60% of records.
- Run A: the protocol also named specificity at 99% recall (descriptive); the scoring script did not produce it and it is not reported.
- Run B: in many batches most records received an identical score and reason, consistent with an agent labelling off-topic records in bulk. Counting batches in which at least 60% of records had the same score and the same reason (compared without regard to capitals), this affected 39 of 77 batches (1,119 records, including one included study). On the 1,297 other-record decisions outside these batches, specificity was 98.5%, or about 37 reads per 1,000.
- Runs A and B: in 17 of 24 reviews the criteria text still contained some of the review's results, such as effect sizes. A check made during the project, not reproduced here, found the same recall with and without them, but it rests on only five reviews: it sampled 8, and 3 were unusable because their screening agent had filled records it did not score with a default score of 2. The check did not cover the results text in runs C to E.
- Run C: the protocol required batches with more than 60% identical outputs to be screened again; none was found.
- The held-back set had 24 reviews (13 independent clusters), not the 30 the goal required.

### A third reviewer and other attempts

We also tested a conventional model (word features and MedCPT embeddings [19] with gradient boosting) once on the held-back reviews, and several two-reviewer, adjudicator, third-reviewer and stopping rules. The last was a confirmation test with a protocol of 10 December 2026. It used sets 2 and 3 of Table 5 (933 records, 99 included studies) on which the two prompts had been scored but the third reviewer had not. A third reviewer (Claude Opus) rescored records that the two-prompt rule had kept and for which a trial registry entry or open full-text methods were available. It was to be adopted only if it lost no further meta-analysable included study.

### Heart reviews from an outside data set

Separately from runs A to E, the same model and first prompt were applied to two random samples of 40 reviews each from the heart test set of Chan and colleagues (article [20]; data set [21]); the second sample was drawn from reviews not used in the first. The input was richer than in runs A to E: the review's title, objective and full selection criteria. Only reviews whose selection criteria mention randomisation were eligible, at most 50 records were drawn at random for each review, and abstracts were cut at 2,500 characters. These figures are therefore not comparable with runs A to E. Each sample had a protocol in the repository (8 and 10 December 2026), with the same cut-off. The primary question was the share of included studies kept, with a bar of 98%. In the second sample, six batches were first read with shortened abstracts and were screened again before any label was opened.

In a follow-up fixed before any judgement, 30 records from the first sample that the review authors had read in full and the screener had rejected were mixed, unmarked, with 10 that it had kept. One clinician, the author, judged from title and abstract whether each should pass to full text; "unsure" counted as pass. Departing from the plan, another AI reading of each record (criterion-by-criterion verdicts and a conclusion, made without the labels or scores) was shown before every answer, so anchoring cannot be excluded.

### Two smaller outside checks

Each had a protocol written before screening and used the first prompt and cut-off 25. The first used the 403 records of a GLP-1 receptor agonist outcome-trial search from another project of the author, with that project's criteria; the nine primary trial reports with a PubMed identifier in its file were the included records. The second used 10 recent meta-analyses on lipid-lowering, colchicine, and SGLT2 inhibitor or finerenone topics, with table-listed trials as included records and a broad topic sample as other records.

### Later new reviews

After runs A to E, the model scored 24 further reviews with both the first prompt and the second, more inclusive one, in three sets, each under a later protocol. None of the 24 had been screened before.

- **Set 1:** 14 drug reviews; pools of up to 100 records per review.
- **Set 2:** 6 reviews of devices or myosin inhibitors; pools of up to 150 records.
- **Set 3:** 4 reviews whose search returned at least 2,000 records, the only four of 26 searched that did; the other 22 were not scored. Pools of up to 150 records.

Titles had to name a drug, drug class or device from a fixed list. An AI agent wrote one PubMed search for each review from its title and criteria text; it was combined with a randomised-trial filter and limited to 2016 up to one year after the latest included trial. Included records were the retrieved trials among the review's included studies that PubMed labels as trials, published from 2016 (at most 40 per review); the rest of each pool was a random sample of other hits, from which records of non-trial types or that could not be retrieved were removed (38.9% of those sampled: 37.1%, 38.5% and 43.3% in sets 1 to 3). The criteria text was built as for runs A to E; it was not read for statements of results. Agents for set 1 read the frozen prompt files; agents for sets 2 and 3 were given the prompt rules restated in their instructions.

The primary question of the set 1 protocol was recall when only records that both prompts scored below 25 were excluded, with a claim of 99% only if the one-sided 95% lower limit reached 99%. The protocols for sets 2 and 3 tested a rule for stopping reading in score order (Table 3). Figures for the first prompt alone, and figures for both prompts in sets 2 and 3 and across sets, are post hoc.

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
| E without the development review (post hoc) | 6 | 42 | 1 | 103 | 694 | 97.7 (87.9 to 99.6) | 97.2 | 87.1 (84.6 to 89.2) | 5 of 6 |
| E, two reviews not screened before (post hoc) | 2 | 12 | 1 | 49 | 235 | 92.3 (66.7 to 98.6) | 91.7 | 82.7 (77.9 to 86.7) | 1 of 2 |

**Run A** failed its success rule: recall 96.8% and projected reading 15.0% of records. At the secondary cut-off of 30, recall was 96.0% (242 of 252), specificity 75.2% and projected reading 12.9%. With corrected scoring (post hoc) recall at 25 was 99.2% and projected reading 15.6%, so the 3% limit was still missed.

**Run B** met its success rule (recall 97.8%; about 30 reads per 1,000 records, or 10 minutes at 20 seconds, 15 at 30 and 30 at 60); the 99% goal was not met. Across reviews the median was 30 reads (interquartile range 22 to 33, maximum 63). Corrected (post hoc): median 26, maximum 54.

**Run C** failed its success rule: with a record excluded only if both prompts excluded it, recall was 92.7% (13 missed), specificity 97.8%, about 42 reads per 1,000. Nine of the misses with prompt 1 came from one Cochrane review and, on an unchecked reading of titles, were not trials of its intervention, which suggests errors in our matching of study labels. After the fact, recall with prompt 1 was 97.1% (133 of 137) on included studies taken from PMC tables and 73.8% (31 of 42) on those matched from Cochrane labels.

**Run D** came closest to the goal: recall 99.1%, but the lower interval limit of 97.3% does not support recall of 99% or more. There were about 32 reads per 1,000 (3.2%), and 88% of reviews reached 95% recall, against a requirement of 95%. The three misses were reports from the POINT trial of clopidogrel and aspirin (PMID 29766750), a follow-up of the New Nordic Diet (PMID 24664189) and an interval-training trial in sedentary older people (PMID 29963733).

**Run E.** Five of its seven reviews had been screened before (Methods). The development review, used to choose the cut-off, supplied 40 of the 83 included studies, all kept. Without it (post hoc), recall was 97.7% (42 of 43) and specificity 87.1%; on the two reviews not screened before it was 92.3% (12 of 13; Wilson 66.7% to 98.6%) and specificity 82.7% (Table 1). Two reviews are far too few to estimate performance on new real searches. On all seven searches specificity was 84.4%, or about 175 reads per 1,000 records. Projected reading at 20 seconds per record ranged from 10 to 180 minutes (median 70) and fitted within one hour for three of seven reviews (two at 30 seconds) (Figure 3). These projections apply the pass rate of the filtered sample to all hits. If the publication-type filter were first applied to each whole search, the median would be about 53 minutes (four of seven within one hour); if instead every record of the removed types had to be read, it would be about 237 minutes (one of seven). For the two unused reviews the projections were 33 and 131 minutes.

### Characteristics of the reviews and records

Table 2 gives the main features of the reviews and pools in each run (post hoc description, calculated from the stored files).

**Table 2.** Reviews and record pools by run. Includes per review and records per review are medians (range). Cochrane reviews are those with study labels matched by author and year; the others are PMC articles with PMIDs in a table.

| Run | Reviews (Cochrane / PMC) | Records | Distinct PMIDs | Included | Included per review | Records per review | Reviews screened in an earlier run |
|---|---|---|---|---|---|---|---|
| A | 24 (4 / 20) | 1,034 | 760 | 252 | 9 (5 to 20) | 30 (10 to 80) | 0 |
| B | 24 (4 / 20) | 2,682 | 2,582 | 267 | 9 (5 to 33) | 112 (87 to 130) | 24 (run A) |
| C | 20 (3 / 17) | 2,328 | 2,309 | 179 | 7 (5 to 30) | 117 (95 to 142) | 0 |
| D | 25 (0 / 25) | 2,853 | 2,833 | 320 | 9 (5 to 40) | 116 (92 to 137) | 0 |
| E | 7 (0 / 7) | 1,004 | 1,002 | 83 | 7 (5 to 40) | 151 (103 to 170) | 5 |

Clinical topic, population, intervention and publication year of the reviews were not tabulated.

### A conventional model and added rules

The word-feature and embedding model missed none of 267 included studies on the held-back reviews but excluded only 2 of 9,942 records, so it saved no work. Table 3 lists the main further attempts. The last column says how each row was checked: only rows marked "report file" or "recomputed" have figures that code in this package reads from stored outputs; rows marked "unverified summary" are copied from the project's comparison document, were not recalculated, and their protocols are in the public repository but not in this package. Source lines for each row are in results/table3_sources.md.

**Table 3.** Further tests of ways to reduce human reading. We chose them for this paper after the results were known, one line for each approach that aimed to cut reading; the repository holds more protocols than are listed. Evidence: R, report file read by the code in this package; C, recomputed from stored outputs (Table 5); U, unverified summary. "Share" is the share of records left for a person. Sets 1 to 3 are those of Table 5; shares of search hits for them apply the pass rate of publication-type-filtered samples to all hits.

| What was tried | Result | Evidence |
|---|---|---|
| Two prompts plus an adjudicating model, real-search pools | Failed: recall 96.7%, share 5.6% | U |
| Revised version of the adjudicator approach, on new pools | Failed: recall 94.0%, share 2.6% | U |
| Trial registry as a screening source | Failed: 69 of 96 registered included trials retrieved | U |
| Exclude only if both prompts score below 25; 14 new drug reviews, AI-written searches (set 1) | 152 of 155 kept (98.1%); 99% not shown; share about 32% of search hits | R and C |
| A stronger model (Claude Opus) as third reviewer on borderline records, with extra evidence or the review's full criteria | All failed the rule of no further included study lost | U |
| Read in score order, stop after 75 records in a row without an include; 6 reviews (set 2) | 67 of 67 found; share 39.7% (target 10% or less) | U |
| The same rule on 4 large searches (set 3; underpowered by its own rule) | Recall 62.5% at a 2.3% share: unsafe | U |
| Active learning on top of the scores | Failed | U |
| Use a previous review's list to narrow the search | Failed: 58.2% of includes recoverable | R |
| Third reviewer with registry or full-text evidence, on two further pools | Failed: 3 of 99 included studies lost, none allowed | R |

AI, artificial intelligence.

**The third-reviewer test failed.** The third reviewer scored 258 records, excluded 95 of them and lost 3 of the 99 included studies (none of the three was flagged in advance as unusable in a meta-analysis). It was not adopted. Other development tests did not produce a rule that met the goal.

Later tests on further reviews that involved no scoring by the screener also failed their bars. Adding PubMed's similar articles to 22 AI-written searches recovered all 5 missed included studies but added 24.6% more records (bar 20%). A rule linking reports to already-known trials by trial acronym was right for 338 of 350 links (96.6%; bar 98%). In heart failure topics, lists from earlier reviews plus newer records reached 168 of 212 study and review pairs (79.2%; bar 98%; 164 of 207 after removing two wrong identifiers), a narrower search learnt from earlier reviews retrieved 64 of 72 (bar: all), and a fixed design filter on a further topic kept 32 of 34 reference studies at 28.2% of records (bar: all).

### Heart reviews from an outside data set

**Table 4.** Two random samples of 40 Cochrane heart reviews, scored with the first prompt at the fixed cut-off. Records kept, out of the number in each group.

| Sample | Records | Included studies | Excluded by the authors after full text | Other cited records |
|---|---|---|---|---|
| First | 1,744 | 175 of 177 (98.9%) | 271 of 676 (40.1%) | 32 of 891 (3.6%) |
| Second | 1,740 | 155 of 158 (98.1%) | 297 of 598 (49.7%) | 70 of 984 (7.1%) |
| Both | 3,484 | 330 of 335 (98.5%) | 568 of 1,274 (44.6%) | 102 of 1,875 (5.4%) |

The pooled share of included studies kept was 98.5% (bootstrap over reviews 97.0% to 99.7%). This met the protocol's 98% bar as a point estimate only; the second sample alone was close to 98%, and the goal of 99% was not reached. The review authors had passed the full-text exclusions at screening, so the screener was much stricter than they were. In a later check of the first sample, one clinician (the author) passed 6 of 30 randomly chosen records that the review authors had read in full and the screener had rejected, and 9 of 10 that it had kept. This met the rule fixed beforehand for calling the extra strictness mostly justified (8 or fewer of 30). The check was not blind (Methods) and does not measure missed included studies. In the first sample, at least 17 records had an abstract belonging to another study. Chan and colleagues reported 96.9% [20]; this is not a head-to-head comparison, because we used full selection criteria, at most 50 randomly drawn records per review, and only reviews whose criteria mention randomisation.

### Recall on later new reviews

**Table 5.** Recall and specificity on later new reviews (exclude if score below 25). "Both prompts" excludes a record only if both score it below 25. Intervals are Wilson 95%.

| Set | Reviews | Records | Included | First prompt: kept | Recall % (interval) | Specificity % | Both prompts: kept | Specificity % |
|---|---|---|---|---|---|---|---|---|
| 1 | 14 | 885 | 155 | 135 | 87.1 (80.9 to 91.5) | 70.4 | 152 | 60.0 |
| 2 | 6 | 579 | 67 | 65 | 97.0 (89.8 to 99.2) | 73.4 | 67 | 57.0 |
| 3 (large searches) | 4 | 354 | 32 | 25 | 78.1 (61.2 to 89.0) | 81.1 | 32 | 69.9 |
| All | 24 | 1,818 | 254 | 225 | 88.6 (84.1 to 91.9) | 73.6 | 251 | 61.1 |
| All, without three suspect batches | 22 | 1,741 | 240 | 225 | 93.8 (89.9 to 96.2) | 72.5 | 237 | 61.2 |

With the first prompt alone, recall on these reviews was below that of each of runs A to E (bootstrap over the 24 reviews 78.7% to 95.9%). In set 1, three batches (77 records from two reviews) had no first-prompt score above 8 and held 14 included studies, all excluded by the first prompt and all kept by the second. The reasons written beside some of these scores describe trials that look eligible, so we judged, after seeing the results, that the scoring was faulty. Nothing was scored again, and the table gives the figures with and without these batches. A small batch in set 3 (8 records, highest score 12) held one included study, excluded by the first prompt and kept by the second; it is counted as scored.

Excluding only records that both prompts rejected kept 251 of 254 (98.8%; Wilson 96.6% to 99.6%), but excluded only 61.1% of other records. In set 1, where this was the protocol's rule, it kept 152 of 155 (98.1%); the one-sided 95% lower limit was 95.1%, so 99% recall was not claimed. All three misses came from one review of adverse effects. In sets 2 and 3 it kept all 99 included studies (lower Wilson limit 96.3%).

These figures are conditional on the search. The pools held 254 of 288 eligible trials; the other 34, all in set 1, were not retrieved or exceeded the cap, and search recall in set 1 ranged from 0.18 to 1.00 by review. In set 3, three batches of the second prompt were first read by an agent that shortened abstracts; they were screened again before results were inspected. With the discarded outputs, both prompts would have kept 31 of 32 in set 3 (specificity 70.8%). In set 1 some agents read large input files in pieces, and one second-prompt agent at first omitted records in two batches; in set 2 one omitted record was scored separately.

### Pooled estimates

Pooling across runs was post hoc, and the runs share some reviews and studies. The best single estimate counts each PubMed record once and takes its interval from resampling whole reviews: 667 of 691 included records were kept, 96.5% (bootstrap over 71 reviews 95.1% to 98.5%; Wilson 94.9% to 97.7%). It covers runs B to E without the development review and not the later new reviews (Table 5). The 691 distinct records come from 809 included-study entries, because 84 entries sit on records that appear in more than one review or run; every record missed in one review was missed in all reviews in which it appeared. Four other run E reviews had also been screened before, so the pools still include repeat looks. Table 6 gives the other pooled estimates, which are less independent or were chosen after seeing results.

**Table 6.** Pooled recall at cut-off 25. Intervals are 95% intervals; Wilson intervals ignore clustering, the bootstrap resamples whole reviews. All rows except the last are post hoc; the last is the estimate named in the run D protocol.

| Estimate | Included studies kept | % | Wilson interval | Bootstrap interval | Note |
|---|---|---|---|---|---|
| Each record counted once (best single estimate) | 667 of 691 | 96.5 | 94.9 to 97.7 | 95.1 to 98.5 | runs B to E without the development review |
| All entries, run B corrected | 785 of 809 | 97.0 | 95.6 to 98.0 | 94.5 to 98.9 | same runs; entries repeat across reviews |
| All entries, run B as recorded | 784 of 809 | 96.9 | 95.5 to 97.9 | not computed | same runs |
| All entries with the development review | 825 of 849 | 97.2 | 95.8 to 98.1 | 94.7 to 98.9 | development review chose the cut-off |
| Entries from PMC reviews only | 701 of 712 | 98.5 | 97.3 to 99.1 | 97.3 to 99.4 | restriction chosen after seeing that Cochrane-matched studies did worst |
| Run D protocol estimate (runs B and C, strictly verified) | 740 of 754 | 98.1 | 96.9 to 98.9 | not computed | part assembled after the results of runs B and C were seen: about 85 studies matched from Cochrane labels were retained and 12 others removed by a matching rule added then |

### Two smaller outside checks

On the 403 records of a separate GLP-1 receptor agonist cardiovascular outcome trial search, all 9 labelled primary reports were kept (95% interval 70.1% to 100%) and 130 records were kept in all. On 10 recent topic meta-analyses (1,060 records), 115 of 116 included studies were kept and 126 records were kept in all.

One further comparison of the screener with one person's screening, on an unpublished update search, is not reported because it uses that person's work and their agreement has not yet been obtained. No result or conclusion in this paper relies on it. [OWNER TO CONFIRM: it does not contradict the conclusions; the handling editor has been told its result in confidence. Report it here if the person agrees.]

## Discussion

The screener did not reach its goal. Among runs A to E and the heart samples, at the fixed cut-off with one prompt, a point estimate of 99% or more was seen only in run D (and, post hoc, in run A after correction); no run had a lower interval limit near 99%, and run C fell to about 92%. On 24 further new reviews the first prompt kept 88.6% of included studies, or 93.8% without three batches that appear to have been scored wrongly. Pooled estimates from runs B to E and the heart samples (about 97% to 98.5%) do not include these reviews. A second prompt raised recall on them to 98.8% at the cost of reading much more. A third reviewer added to reduce reading lost included studies.

The share of reading depended on the record pool: about 3% on broad sample pools in runs B and D, 15% on narrow topic pools, about 17% on the authors' real searches, and more on the further reviews, where specificity was 73.6% with one prompt and 61.1% with two. A real-search test is the closest to practice, but ours was mostly on reviews already screened, in six of its seven reviews the criteria text stated findings or conclusions, and its reading figures assume a search already filtered by publication type; it does not show how the screener would perform on a new review's search.

These figures should not be set directly against published human or software performance [1,2,5,7,10,12,13,14,15,16]: the reviews, record pools, reference standards and cut-offs differ.

Four lessons may be useful to others testing language models as screeners. First, report the record pool: the same cut-off gave specificity from 70% to 99%. Second, check the scoring code with records shared between reviews; correcting our fault changed 8 misses to 2 in one run. Third, agents running a language model may label records in bulk, read shortened text or return scores on a different scale unless the output is checked for it. Fourth, check before each run which reviews have been used before and what text the model is actually shown; we got both wrong.

### Limitations

Each limitation carries a class: F, fixed or reported with a sensitivity analysis; H, a short human step is prepared (HUMAN_STEPS.md); X, fundamental, not repairable with the present data. The same list with evidence is in CHECKS.md.

- The reference standard is the review's included list, built by program and not verified: no person checked the missed studies or a sample of the kept ones. It has matching errors, and unlisted eligible trials count as false positives. [H]
- Recall is conditional on records that reached the pool and on PubMed trial labels; losses at the search step are not counted. In a test with AI-written searches (Table 3) they retrieved as little as 18% of a review's trials. [X]
- The criteria text came from review abstracts written after the reviews were done, and often included results or conclusions. It is not what a team would have at the start of screening. [X]
- The reviews are published and may be in the model's training data. [X]
- Held-back reviews were few (24, in 13 clusters), used twice, and short of the 30 required. [X]
- Runs cannot be repeated exactly: the model was used through an agent program without fixed settings, and it may change or be withdrawn. [X]
- The screener was not compared with independent blind human screening on the same records. Reading time was assumed. [H]
- The later new reviews were restricted to chosen drugs, drug classes or devices and to trials from 2016, used AI-written searches, and in sets 2 and 3 restated prompts; the suspect batches were identified after the results were known and by one reader. Results are given with and without them. [F for the reporting, H for a second blind judge of the batches]
- Run E reused five reviews, including a development review; results are given without the development review and for the two unused reviews, which are too few to stand alone. [F]
- The correction of runs A and B is post hoc, as are all pooled estimates except the one named for run D. [X]
- Characteristics of the reviews are only partly tabulated (Table 2): topic, population, intervention and year are not. [H]
- Pooled counts share studies between runs (691 distinct records among 809 entries, leaving out the development review), so Wilson intervals are optimistic; the best single estimate counts each record once and gives a review-level bootstrap interval (Table 6). [F]
- Specificity at 99% recall, named in protocol A, was not computed; it can be computed from stored outputs. [F, possible, not done]
- Some counts in Table 3 and the outside heart sets were taken from the project's comparison document and report files, not recalculated from screening outputs; Table 3 labels each row. [X for recalculation, F for the labels]
- The literature search was PubMed only, read by one AI assistant from abstracts, and left most of one strategy unread. [H]

### Implications

The screener should not exclude records without a person checking them, and the evidence does not support using it as the only screener. A fair next test (a new study, not reported here) would fix the criteria text from review protocols, use complete real search results from new reviews with dual human decisions as the reference, register the protocol outside the authors' own repository, and plan enough included studies (at least 381 with no misses, for the lower Wilson 95% limit to reach 99%).

## Abbreviations

AI, artificial intelligence; CI, confidence interval; PMC, PubMed Central; PMID, PubMed identifier; STARD, Standards for Reporting of Diagnostic Accuracy Studies.

## Declarations

**Author contributions (CRediT):** Mahmood Ahmad: conceptualization, methodology, software, investigation, data curation, formal analysis, writing (original draft), writing (review and editing) [OWNER TO CONFIRM].

**Funding:** [OWNER TO CONFIRM: funding, or "No specific funding was received."]

**Competing interests:** The author is an editor of the journal to which this paper is submitted. The paper must be handled by an independent editor, with outside peer review, and the author must take no part in editorial decisions about it. The author developed the software evaluated here. [OWNER TO CONFIRM, including any other interests.]

**Ethics:** The study used published bibliographic records and published review reports. No people were studied and no patient data were used; we did not seek ethics committee approval [OWNER TO CONFIRM].

**Data availability:** The stored model outputs, record pools and answer files of runs A to E and of the later new reviews are not in the public repository, partly because they contain abstract text. The protocol and report of the third-reviewer test are in the public repository; they were not there when earlier drafts of this paper were written. [OWNER TO CONFIRM: deposit identifiers, labels, scores and reasons, without abstract text, in a public archive before publication.] The outside heart test set is available under CC BY 4.0 [21].

**Code availability:** https://github.com/mahmood726-cyber/synthesis-screener (MIT licence; public commit 2d8058b, 16 December 2026; no tagged release or archive DOI yet) [OWNER TO CONFIRM: tag a release and archive it]. The code package is named "cardiotitan". The public scripts key scores on review and record. They read stored model outputs that are not public; the repository's report files give the figures as obtained under the protocols. Software: Python 3.13.13, scikit-learn 1.9.0, LightGBM 4.7.0, pandas 2.3.3, NumPy 2.4.6, SciPy 1.17.1.

**Reporting guideline:** STARD 2015 (adapted; Appendix 1 maps every item). The TRIPOD-LLM checklist was not completed.

**AI-use statement:** First, subject of the study: Claude Sonnet, model identifier claude-sonnet-5-5, run as agents inside Claude Code in December 2026, screened every record; the later third-reviewer test used Claude Opus (the session log lists claude-opus-5-5; the identifier of the third-reviewer agents was not extracted) [OWNER TO CONFIRM: dates of each run]. Sampling settings were not controlled. Second, tools: Claude, through Claude Code, helped write the search and analysis code, the run protocols and the searches for the later new reviews, under the author's direction. Third, manuscript: Claude drafted and revised this manuscript, found the scoring fault described, ran the literature search on 22 December 2026 and read its abstracts, and carried out an internal pre-submission review; because the screener tested is also a Claude model, this is not independent peer review. The author is responsible for the content [OWNER TO CONFIRM that they have checked it].

## Figure legends and figures

![Flow diagram: published meta-analyses are split into development reviews, 24 held-back reviews (runs A and B), new reviews (runs C and D) and seven real searches (run E), five of whose reviews had been screened before. For each run it gives records scored, kept, excluded and included studies missed. The goal of 99% recall with at most 3% human reading was not met.](figures/figure1_design.png)

**Figure 1.** Study design and flow of records. Runs A and B used the same 24 held-back reviews. Five of the seven run E reviews had been screened before. The cut-off was fixed on development reviews before runs A to E. Counts are the results as obtained under the protocols (run C: first prompt). The later new-review sets (Table 5) are not shown.

![Dot and interval plot of recall by run, as obtained under each protocol, followed by post hoc figures for later new reviews: run A 96.8%, run B 97.8%, run C 91.6% and 92.7%, run D 99.1%, run E 98.8%, heart samples 98.9% and 98.1%. Diamonds show higher post hoc corrected figures for runs A (99.2%) and B (98.1%). On 24 further new reviews: first prompt 88.6%, or 93.8% without three suspect batches; both prompts 98.8%. A dashed line marks 99%; every interval extends below it or does not reach it.](figures/figure2_recall.png)

**Figure 2.** Share of included studies kept at the fixed cut-off, with Wilson 95% intervals. Blue circles down to the heart samples are the results as obtained under the protocols; diamonds are the post hoc corrected figures for runs A and B. The dashed line is the 99% goal. Intervals ignore clustering within reviews. Run E includes five reviews screened before (Table 1 gives it without the development review). The last three rows (later new reviews, Table 5) are post hoc summaries.

![Horizontal bar chart of projected human reading time for seven real searches of 256 to 8,369 records: 10, 33, 57, 70, 131, 154 and 180 minutes. Three are under the one-hour line.](figures/figure3_reading_time.png)

**Figure 3.** Projected human reading time for each of the seven real searches in run E, at an assumed 20 seconds per record, ordered by number of search hits. Each projection rests on one random sample of the search's hits and has no measure of uncertainty. Times were not measured. The sample pass rate excludes non-trial record types (see Methods). Five of the seven reviews had been screened before; the two that had not are those projected at 33 and 131 minutes.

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
12. Cao C, Sang J, Arora R, Chen D, Kloosterman R, Cecere M, et al. Development of prompt templates for large language model-driven screening in systematic reviews. Ann Intern Med. 2025;178:389-401. doi:10.7326/ANNALS-24-02189. PMID: 39993313.
13. Sanghera R, Thirunavukarasu AJ, El Khoury M, O'Logbon J, Chen Y, Watt A, et al. High-performance automated abstract screening with large language model ensembles. J Am Med Inform Assoc. 2025;32:893-904. doi:10.1093/jamia/ocaf050. PMID: 40119675.
14. Dai ZY, Wang FQ, Shen C, Ji YL, Li ZY, Wang Y, et al. Accuracy of large language models for literature screening in thoracic surgery: diagnostic study. J Med Internet Res. 2025;27:e67488. doi:10.2196/67488. PMID: 40068152.
15. Li M, Sun J, Tan X. Evaluating the effectiveness of large language models in abstract screening: a comparative analysis. Syst Rev. 2024;13:219. doi:10.1186/s13643-024-02609-x. PMID: 39169386.
16. Laignelot F, Martin GL, Ossman M, Pingeon O, Boubaker A, Picovschi E, et al. Large language models show promising performance for some systematic review tasks but call for cautious implementation: a systematic review. J Clin Epidemiol. 2026;194:112221. doi:10.1016/j.jclinepi.2026.112221. PMID: 41831731.
17. Bossuyt PM, Reitsma JB, Bruns DE, Gatsonis CA, Glasziou PP, Irwig L, et al. STARD 2015: an updated list of essential items for reporting diagnostic accuracy studies. BMJ. 2015;351:h5527. doi:10.1136/bmj.h5527. PMID: 26511519.
18. Wilson EB. Probable inference, the law of succession, and statistical inference. J Am Stat Assoc. 1927;22:209-212. doi:10.1080/01621459.1927.10502953.
19. Jin Q, Kim W, Chen Q, Comeau DC, Yeganova L, Wilbur WJ, et al. MedCPT: contrastive pre-trained transformers with large-scale PubMed search logs for zero-shot biomedical information retrieval. Bioinformatics. 2023;39:btad651. doi:10.1093/bioinformatics/btad651. PMID: 37930897.
20. Chan GCK, He E, Leung J, Verspoor K. A comprehensive systematic review dataset is a rich resource for training and evaluation of AI systems for title and abstract screening. Res Synth Methods. 2025;16:308-322. doi:10.1017/rsm.2025.1. PMID: 41626972.
21. Chan G, He E, Leung J, Verspoor K. Title and abstract screening data for systematic review [data set]. Mendeley Data; 2024. doi:10.17632/7sgmg89zb6.1.

## Appendix 1. STARD 2015 checklist, adapted

The "participants" of a diagnostic study are here bibliographic records; the "target condition" is eligibility for the review.

**Table A1.** STARD 2015 checklist, adapted: item number, topic, and where each item is reported or why it is not.

| Item | Topic | Where reported, or why not |
|---|---|---|
| 1 | Identified as an accuracy study | Title, Abstract |
| 2 | Structured abstract | Abstract |
| 3 | Background and intended use | Introduction |
| 4 | Objectives and hypotheses | Introduction (goal); Abstract (primary estimand); Methods, Protocols written in advance |
| 5 | Data collection planned before or after | Methods, Design: retrospective |
| 6 | Eligibility criteria | Methods, Reviews and the reference standard (including the trial-label rule) and Record pools |
| 7 | How eligible records were identified | Methods, Record pools (including the publication-type filter) and Later new reviews |
| 8 | Where and when | PubMed and PMC, December 2026 [OWNER TO CONFIRM: retrieval dates] |
| 9 | Consecutive, random or convenience | Methods: reviews by automated rules; records randomly sampled |
| 10a | Index test | Methods, The screener (model identifier, prompt versions, cut-off; sampling settings not controlled); AI-use statement in Declarations; prompts in the repository |
| 10b | Reference standard | Methods, Reviews and the reference standard |
| 11 | Reason for the reference standard | Methods, Reviews and the reference standard (published inclusion decisions were the only available standard); limits in Limitations |
| 12a | Cut-off for the index test | Fixed at 25 on development reviews |
| 12b | Cut-off for the reference standard | Not applicable |
| 13a | Was the reference standard available to the index test | Labels withheld; access not technically prevented; some results text and training exposure possible |
| 13b | Was the index test available to the reference standard | No: reviews were published before screening |
| 14 | Methods for estimates | Methods, Measures and analysis |
| 15 | Indeterminate results | None: every record received a score |
| 16 | Missing data | Records without abstracts judged from the title |
| 17 | Pre-specified and exploratory analyses | Protocol results given first; correction, further pooling and first-prompt figures on later reviews (Table 5) marked post hoc |
| 18 | Intended sample size | Goal required 30 reviews and 500 included studies on held-back reviews; not reached |
| 19 | Flow | Figure 1 (records scored, kept, excluded and included studies missed in runs A to E), Tables 1, 4 and 5; publication-type filter in Methods |
| 20 | Baseline characteristics | Table 2 (counts and source only; clinical features not tabulated, a gap) |
| 21a | Spectrum of eligible records | Table 2 (partial; severity-type features not applicable) |
| 21b | Spectrum of other records | Pool construction described in Methods |
| 22 | Time between tests | Not applicable |
| 23 | Cross-tabulation | Tables 1 and 5; per review for runs A and B (registered and corrected) in Appendix 2 |
| 24 | Accuracy and precision | Tables 1, 4 and 5 |
| 25 | Adverse events | Not applicable |
| 26 | Limitations | Discussion, Limitations (each classed F, H or X) |
| 27 | Implications for practice | Discussion, Implications |
| 28 | Registration | Not registered externally; protocols committed in the repository |
| 29 | Protocol access | Repository, docs folder |
| 30 | Funding | Declarations |

Items that a language-model screening study would add (for example TRIPOD-LLM) were not completed as a checklist. They are covered only in part: model identifier, prompt versions and cut-off are reported; sampling settings, exact run dates and a fixed application programming interface were not available (Methods, The screener; AI-use statement).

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
