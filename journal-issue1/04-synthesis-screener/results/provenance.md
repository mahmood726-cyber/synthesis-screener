# Numbers traced to project files or commits that are not on GitHub

Compared with origin/master 2d8058b; local HEAD 2d8058b. Made by code/verify_numbers.py.

Sources not on GitHub: PROGRESS.md (not on GitHub); data/processed/corpus.parquet (not on GitHub); data/raw/llm_runs_scratchpad_90a43036/ab4_A (not on GitHub); data/raw/llm_runs_scratchpad_90a43036/ab4_B (not on GitHub); data/raw/llm_runs_scratchpad_90a43036/fresh_A (not on GitHub); data/raw/llm_runs_scratchpad_90a43036/fresh_B (not on GitHub); data/raw/llm_runs_scratchpad_90a43036/llm_dev (not on GitHub); data/raw/llm_runs_scratchpad_90a43036/llm_dev_v2 (not on GitHub); data/raw/llm_runs_scratchpad_90a43036/llm_sealed (not on GitHub); data/raw/llm_runs_scratchpad_90a43036/pmc_strict (not on GitHub); data/raw/llm_runs_scratchpad_90a43036/pool_dev (not on GitHub); data/raw/llm_runs_scratchpad_90a43036/pool_sealed (not on GitHub); data/raw/llm_runs_scratchpad_90a43036/real_search (not on GitHub); data/raw/llm_runs_scratchpad_90a43036/u2_A (not on GitHub); data/raw/llm_runs_scratchpad_90a43036/u2_B (not on GitHub); data/raw/llm_runs_scratchpad_90a43036/u_A (not on GitHub); data/raw/llm_runs_scratchpad_90a43036/u_B (not on GitHub)

## A. Not stated anywhere on GitHub (1 passages)

- | All entries with the development review | 825 of 849 | 97.2 | 95.8 to 98.1 | 94.7 to 98.9 |  
  from: data/raw/llm_runs_scratchpad_90a43036/pool_sealed, data/raw/llm_runs_scratchpad_90a43036/fresh_A, data/raw/llm_runs_scratchpad_90a43036/pmc_strict, data/raw/llm_runs_scratchpad_90a43036/real_search

## B. Computed from non-public files, but every number also appears in a public file (108 passages)

The match is by number only, within one public file; it does not prove the file states the same thing.

- | A, corrected (post hoc) | 24 | 250 | 2 | 255 | 527 | 99.2 (97.2 to 99.8) | 99.2 | 67.4 (64.0 to 70.6) | 22 of 24 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet; public: journal-issue1/04-synthesis-screener/manuscript.md
- | B, corrected (post hoc) | 24 | 262 | 5 | 20 | 2395 | 98.1 (95.7 to 99.2) | 98.6 | 99.2 (98.7 to 99.5) | 21 of 24 |  
  from: data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: journal-issue1/04-synthesis-screener/manuscript.md
- | C, prompt 1, registered | 20 | 164 | 15 | 35 | 2114 | 91.6 (86.6 to 94.9) | 93.4 | 98.4 (97.7 to 98.8) | 15 of 20 |  
  from: data/raw/llm_runs_scratchpad_90a43036/fresh_A; public: journal-issue1/04-synthesis-screener/manuscript.md
- | C, prompt 3, registered | 20 | 166 | 13 | 44 | 2105 | 92.7 (88.0 to 95.7) | 94.7 | 98.0 (97.3 to 98.5) | 16 of 20 |  
  from: data/raw/llm_runs_scratchpad_90a43036/fresh_B; public: journal-issue1/04-synthesis-screener/manuscript.md
- | D, registered | 25 | 317 | 3 | 27 | 2506 | 99.1 (97.3 to 99.7) | 99.1 | 98.9 (98.5 to 99.3) | 22 of 25 |  
  from: data/raw/llm_runs_scratchpad_90a43036/pmc_strict; public: journal-issue1/04-synthesis-screener/manuscript.md
- | E, registered | 7 | 82 | 1 | 144 | 777 | 98.8 (93.5 to 99.8) | 97.6 | 84.4 (81.9 to 86.6) | 6 of 7 |  
  from: data/raw/llm_runs_scratchpad_90a43036/real_search; public: journal-issue1/04-synthesis-screener/manuscript.md
- recall was 96.8% (244 of 252) in run A, 97.8% (261 of 267) in B, 91.6% (164 of 179) in C, 99.1% (317 of 320) in D and 98.8% (82 of 83) in E.  
  from: data/raw/llm_runs_scratchpad_90a43036/fresh_A, data/raw/llm_runs_scratchpad_90a43036/pmc_strict, data/raw/llm_runs_scratchpad_90a43036/real_search; public: journal-issue1/04-synthesis-screener/manuscript.md
- Five of the seven reviews in E had been screened before; on the other two, recall was 92.3% (12 of 13).  
  from: data/raw/llm_runs_scratchpad_90a43036/real_search; public: journal-issue1/04-synthesis-screener/manuscript.md
- Specificity was 69.6% in A, 98.0% to 99.1% in B to D and 84.4% in E.  
  from: data/raw/llm_runs_scratchpad_90a43036/fresh_B, data/raw/llm_runs_scratchpad_90a43036/pmc_strict, data/raw/llm_runs_scratchpad_90a43036/real_search; public: README.md
- corrected recall was 99.2% and 98.1%.  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: README.md
- used 24 held-back reviews with small (run A) and larger (B) samples of records, 20 and 25 new reviews (C, D),  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/fresh_A, data/raw/llm_runs_scratchpad_90a43036/pmc_strict; public: README.md
- 24 held-back reviews; up to 20 included studies and up to 60 randomly drawn topic records per review; 1,034 records (760 different PMIDs), 252 included.  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet; public: journal-issue1/04-synthesis-screener/manuscript.md
- sampled to at most 150 records; included studies were guaranteed to be present; 2,682 records, 267 included.  
  from: data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: docs/COMPARISON.md
- 20 reviews never screened before; 2,328 records, 179 included.  
  from: data/raw/llm_runs_scratchpad_90a43036/fresh_A; public: README.md
- 25 PMC meta-analyses never screened before; 2,853 records, 320 included.  
  from: data/raw/llm_runs_scratchpad_90a43036/pmc_strict; public: docs/COMPARISON.md
- ; 1,004 records, 83 included. These reviews were not all new  
  from: data/raw/llm_runs_scratchpad_90a43036/real_search; public: README.md
- was chosen on eight development reviews (586 records, 103 included)  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_dev; public: docs/llm_sealed_preregistration.md
- recall of at least 99% (pooled and averaged over reviews), at least 95% of reviews reaching 95% recall, and at most 3% of records read by a person, on at least 30 held-back reviews and 500 included studies  
  from: PROGRESS.md; public: journal-issue1/04-synthesis-screener/code/verify_numbers.py
- No interval reached 99% at its lower limit  
  from: data/raw/llm_runs_scratchpad_90a43036/fresh_A, data/raw/llm_runs_scratchpad_90a43036/pmc_strict, data/raw/llm_runs_scratchpad_90a43036/real_search; public: README.md
- reviews reaching 95% recall  
  from: PROGRESS.md; public: README.md
- Reviews with recall of 95% or more  
  from: PROGRESS.md; public: README.md
- Of 383 table-cited PMIDs in the 25 reviews, 320 were counted; 10 were dropped as non-trial types, 49 for lack of a trial label and 4 for other reasons.  
  from: data/raw/llm_runs_scratchpad_90a43036/pmc_strict; public: journal-issue1/04-synthesis-screener/manuscript.md
- Of 148 table-cited PMIDs in the seven reviews, 83 were counted; 1 was a non-trial type, 45 had no trial label and 19 others were not retrieved or fell outside the cap.  
  from: data/raw/llm_runs_scratchpad_90a43036/real_search; public: docs/COMPARISON.md
- three stored development runs (eight reviews, 586 records, 103 included, screened twice; four reviews, 1,434 records, 50 included)  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_dev, data/raw/llm_runs_scratchpad_90a43036/llm_dev_v2, data/raw/llm_runs_scratchpad_90a43036/pool_dev; public: journal-issue1/04-synthesis-screener/manuscript.md
- changed no count of missed included studies at any cut-off from 15 to 40, and specificity by at most 0.001  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_dev, data/raw/llm_runs_scratchpad_90a43036/llm_dev_v2, data/raw/llm_runs_scratchpad_90a43036/pool_dev; public: journal-issue1/04-synthesis-screener/code/verify_numbers.py
- moving run A from below to above 99%  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet; public: README.md
- In the set used, two of 35 batches had an identical score and reason for more than 60% of records.  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed; public: docs/COMPARISON.md
- this affected 39 of 77 batches (1,119 records, including one included study). On the 1,297 other-record decisions outside these batches, specificity was 98.5%, or about 37 reads per 1,000  
  from: data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: docs/COMPARISON.md
- The held-back set had 24 reviews (13 independent clusters), not the 30 the goal required.  
  from: data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/llm_sealed, PROGRESS.md; public: README.md
- With corrected scoring (post hoc) recall at 25 was 99.2% and projected reading 15.6%, so the 3% limit was still missed.  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet; public: README.md
- Across reviews the median was 30 reads (interquartile range 22 to 33, maximum 63). Corrected (post hoc): median 26, maximum 54.  
  from: data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: docs/COMPARISON.md
- recall with prompt 1 was 97.1% (133 of 137) on included studies taken from PMC tables and 73.8% (31 of 42)  
  from: data/raw/llm_runs_scratchpad_90a43036/fresh_A; public: docs/COMPARISON.md
- recall 99.1%, but the lower interval limit of 97.3% does not support recall of 99% or more. There were about 32 reads per 1,000 (3.2%), and 88% of reviews reached 95% recall, against a requirement of 95%.  
  from: data/raw/llm_runs_scratchpad_90a43036/pmc_strict; public: docs/COMPARISON.md
- (PMID 29766750), a follow-up of the New Nordic Diet (PMID 24664189) and an interval-training trial in sedentary older people (PMID 29963733)  
  from: data/raw/llm_runs_scratchpad_90a43036/pmc_strict; public: journal-issue1/04-synthesis-screener/code/verify_numbers.py
- On all seven searches specificity was 84.4%, or about 175 reads per 1,000 records. Projected reading at 20 seconds per record ranged from 10 to 180 minutes (median 70) and fitted within one hour for three of seven reviews (two at 30 seconds)  
  from: data/raw/llm_runs_scratchpad_90a43036/real_search; public: docs/COMPARISON.md
- The development review, used to choose the cut-off, supplied 40 of the 83 included studies, all kept. Without it (post hoc), recall was 97.7% (42 of 43) and specificity 87.1%; on the two reviews not screened before it was 92.3% (12 of 13; Wilson 66.7% to 98.6%) and specificity 82.7%  
  from: data/raw/llm_runs_scratchpad_90a43036/real_search; public: journal-issue1/04-synthesis-screener/manuscript.md
- | E without the development review (post hoc) | 6 | 42 | 1 | 103 | 694 | 97.7 (87.9 to 99.6) | 97.2 | 87.1 (84.6 to 89.2) | 5 of 6 |  
  from: data/raw/llm_runs_scratchpad_90a43036/real_search; public: journal-issue1/04-synthesis-screener/manuscript.md
- | E, two reviews not screened before (post hoc) | 2 | 12 | 1 | 49 | 235 | 92.3 (66.7 to 98.6) | 91.7 | 82.7 (77.9 to 86.7) | 1 of 2 |  
  from: data/raw/llm_runs_scratchpad_90a43036/real_search; public: journal-issue1/04-synthesis-screener/manuscript.md
- about 85 studies matched from Cochrane labels were retained and 12 others removed  
  from: PROGRESS.md; public: docs/COMPARISON.md
- 667 of 691 included records were kept, 96.5% (bootstrap over 71 reviews 95.1% to 98.5%; Wilson 94.9% to 97.7%)  
  from: data/raw/llm_runs_scratchpad_90a43036/pool_sealed, data/raw/llm_runs_scratchpad_90a43036/fresh_A, data/raw/llm_runs_scratchpad_90a43036/pmc_strict, data/raw/llm_runs_scratchpad_90a43036/real_search; public: journal-issue1/04-synthesis-screener/manuscript.md
- The 691 distinct records come from 809 included-study entries, because 84 entries sit on records that appear in more than one review or run  
  from: data/raw/llm_runs_scratchpad_90a43036/pool_sealed, data/raw/llm_runs_scratchpad_90a43036/fresh_A, data/raw/llm_runs_scratchpad_90a43036/pmc_strict, data/raw/llm_runs_scratchpad_90a43036/real_search; public: journal-issue1/04-synthesis-screener/manuscript.md
- | Each record counted once (best single estimate) | 667 of 691 | 96.5 | 94.9 to 97.7 | 95.1 to 98.5 |  
  from: data/raw/llm_runs_scratchpad_90a43036/pool_sealed, data/raw/llm_runs_scratchpad_90a43036/fresh_A, data/raw/llm_runs_scratchpad_90a43036/pmc_strict, data/raw/llm_runs_scratchpad_90a43036/real_search; public: journal-issue1/04-synthesis-screener/manuscript.md
- | All entries, run B corrected | 785 of 809 | 97.0 | 95.6 to 98.0 | 94.5 to 98.9 |  
  from: data/raw/llm_runs_scratchpad_90a43036/pool_sealed, data/raw/llm_runs_scratchpad_90a43036/fresh_A, data/raw/llm_runs_scratchpad_90a43036/pmc_strict, data/raw/llm_runs_scratchpad_90a43036/real_search; public: journal-issue1/04-synthesis-screener/manuscript.md
- | All entries, run B as recorded | 784 of 809 | 96.9 | 95.5 to 97.9 | not computed |  
  from: data/raw/llm_runs_scratchpad_90a43036/pool_sealed, data/raw/llm_runs_scratchpad_90a43036/fresh_A, data/raw/llm_runs_scratchpad_90a43036/pmc_strict, data/raw/llm_runs_scratchpad_90a43036/real_search; public: journal-issue1/04-synthesis-screener/manuscript.md
- | Entries from PMC reviews only | 701 of 712 | 98.5 | 97.3 to 99.1 | 97.3 to 99.4 |  
  from: data/raw/llm_runs_scratchpad_90a43036/pool_sealed, data/raw/llm_runs_scratchpad_90a43036/fresh_A, data/raw/llm_runs_scratchpad_90a43036/pmc_strict, data/raw/llm_runs_scratchpad_90a43036/real_search; public: journal-issue1/04-synthesis-screener/manuscript.md
- | A | 24 (4 / 20) | 1,034 | 760 | 252 | 9 (5 to 20) | 30 (10 to 80) | 0 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet; public: journal-issue1/04-synthesis-screener/manuscript.md
- | B | 24 (4 / 20) | 2,682 | 2,582 | 267 | 9 (5 to 33) | 112 (87 to 130) | 24 (run A) |  
  from: data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: journal-issue1/04-synthesis-screener/manuscript.md
- | C | 20 (3 / 17) | 2,328 | 2,309 | 179 | 7 (5 to 30) | 117 (95 to 142) | 0 |  
  from: data/raw/llm_runs_scratchpad_90a43036/fresh_A; public: journal-issue1/04-synthesis-screener/manuscript.md
- | D | 25 (0 / 25) | 2,853 | 2,833 | 320 | 9 (5 to 40) | 116 (92 to 137) | 0 |  
  from: data/raw/llm_runs_scratchpad_90a43036/pmc_strict; public: journal-issue1/04-synthesis-screener/manuscript.md
- | E | 7 (0 / 7) | 1,004 | 1,002 | 83 | 7 (5 to 40) | 151 (103 to 170) | 5 |  
  from: data/raw/llm_runs_scratchpad_90a43036/real_search; public: journal-issue1/04-synthesis-screener/manuscript.md
- a point estimate of 99% or more was seen only in run D (and, post hoc, in run A after correction)  
  from: data/raw/llm_runs_scratchpad_90a43036/pmc_strict, data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet; public: README.md
- run C fell to about 92%  
  from: data/raw/llm_runs_scratchpad_90a43036/fresh_A; public: docs/COMPARISON.md
- Pooled estimates from runs B to E and the heart samples (about 97% to 98.5%)  
  from: data/raw/llm_runs_scratchpad_90a43036/pool_sealed, data/raw/llm_runs_scratchpad_90a43036/fresh_A, data/raw/llm_runs_scratchpad_90a43036/pmc_strict, data/raw/llm_runs_scratchpad_90a43036/real_search; public: README.md
- about 3% on broad sample pools in runs B and D, 15% on narrow topic pools, about 17% on the authors' real searches  
  from: data/raw/llm_runs_scratchpad_90a43036/pool_sealed, data/raw/llm_runs_scratchpad_90a43036/real_search; public: README.md
- changed 8 misses to 2 in one run  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet; public: README.md
- (24, in 13 clusters), used twice, and short of the 30 required  
  from: data/processed/corpus.parquet, PROGRESS.md; public: README.md
- (691 distinct records among 809 entries, leaving out the development review)  
  from: data/raw/llm_runs_scratchpad_90a43036/pool_sealed, data/raw/llm_runs_scratchpad_90a43036/fresh_A, data/raw/llm_runs_scratchpad_90a43036/pmc_strict, data/raw/llm_runs_scratchpad_90a43036/real_search; public: journal-issue1/04-synthesis-screener/manuscript.md
- run A 96.8%, run B 97.8%, run C 91.6% and 92.7%, run D 99.1%, run E 98.8%, heart samples 98.9% and 98.1%. Diamonds show higher post hoc corrected figures for runs A (99.2%) and B (98.1%).  
  from: data/raw/llm_runs_scratchpad_90a43036/fresh_A, data/raw/llm_runs_scratchpad_90a43036/fresh_B, data/raw/llm_runs_scratchpad_90a43036/pmc_strict, data/raw/llm_runs_scratchpad_90a43036/real_search, data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: docs/COMPARISON.md
- Goal required 30 reviews and 500 included studies  
  from: PROGRESS.md; public: journal-issue1/04-synthesis-screener/code/verify_numbers.py
- | CD003331_pub6 | 20/20 | 26/60 | 20/20 | 26/60 | 32/33 | 96/97 | 32/33 | 96/97 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: docs/COMPARISON.md
- | CD009752_pub3 | 5/5 | 3/6 | 5/5 | 3/6 | 5/5 | 113/115 | 5/5 | 113/115 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: journal-issue1/04-synthesis-screener/manuscript.md
- | CD011197_pub3 | 8/9 | 3/13 | 8/9 | 2/13 | 8/9 | 105/105 | 8/9 | 105/105 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: journal-issue1/04-synthesis-screener/manuscript.md
- | CD014808_pub2 | 8/8 | 0/3 | 8/8 | 0/3 | 8/8 | 79/79 | 8/8 | 79/79 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: journal-issue1/04-synthesis-screener/code/verify_numbers.py
- | PMC12550003 | 6/6 | 4/8 | 6/6 | 4/8 | 6/6 | 108/108 | 6/6 | 108/108 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: docs/COMPARISON.md
- | PMC12604377 | 18/20 | 6/13 | 20/20 | 1/13 | 18/20 | 101/101 | 18/20 | 101/101 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: journal-issue1/04-synthesis-screener/manuscript.md
- | PMC12604903 | 10/11 | 2/15 | 11/11 | 4/15 | 11/11 | 109/109 | 11/11 | 109/109 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: journal-issue1/04-synthesis-screener/manuscript.md
- | PMC12663531 | 9/10 | 6/10 | 10/10 | 6/10 | 9/10 | 110/110 | 10/10 | 110/110 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: journal-issue1/04-synthesis-screener/manuscript.md
- | PMC12751766 | 11/12 | 3/14 | 11/12 | 2/14 | 11/12 | 98/99 | 11/12 | 98/99 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: README.md
- | PMC12849425 | 9/9 | 52/60 | 9/9 | 52/60 | 9/9 | 101/102 | 9/9 | 101/102 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: journal-issue1/04-synthesis-screener/manuscript.md
- | PMC13033078 | 5/5 | 6/11 | 5/5 | 5/11 | 5/5 | 99/99 | 5/5 | 99/99 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: README.md
- | PMC13056668 | 7/7 | 2/3 | 7/7 | 2/3 | 7/7 | 118/119 | 7/7 | 118/119 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: journal-issue1/04-synthesis-screener/manuscript.md
- | PMC13134098 | 10/10 | 58/60 | 10/10 | 58/60 | 10/10 | 91/91 | 10/10 | 91/91 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: docs/COMPARISON.md
- | PMC13209865 | 9/9 | 60/60 | 9/9 | 60/60 | 9/9 | 95/96 | 9/9 | 95/96 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: docs/COMPARISON.md
- | PMC13276276 | 6/6 | 46/60 | 6/6 | 46/60 | 6/6 | 101/102 | 6/6 | 102/102 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: journal-issue1/04-synthesis-screener/manuscript.md
- | PMC13374707 | 14/14 | 49/60 | 14/14 | 49/60 | 14/14 | 86/87 | 14/14 | 86/87 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: docs/COMPARISON.md
- | PMC13418259 | 9/9 | 60/60 | 9/9 | 60/60 | 9/9 | 85/85 | 9/9 | 85/85 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: docs/COMPARISON.md
- | PMC13487462 | 4/5 | 51/60 | 5/5 | 52/60 | 5/5 | 115/117 | 5/5 | 115/117 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: journal-issue1/04-synthesis-screener/manuscript.md
- | PMC13511761 | 20/20 | 19/60 | 20/20 | 19/60 | 22/22 | 92/96 | 22/22 | 93/96 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: docs/COMPARISON.md
- | PMC13570228 | 8/8 | 9/15 | 8/8 | 9/15 | 8/8 | 88/91 | 8/8 | 88/91 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: docs/COMPARISON.md
- | PMC13574621 | 17/17 | 21/60 | 17/17 | 11/60 | 17/17 | 100/103 | 17/17 | 100/103 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: docs/COMPARISON.md
- | PMC13718292 | 5/5 | 2/10 | 5/5 | 2/10 | 5/5 | 121/121 | 5/5 | 121/121 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: journal-issue1/04-synthesis-screener/manuscript.md
- | PMC13760232 | 13/14 | 56/60 | 14/14 | 54/60 | 14/14 | 92/92 | 14/14 | 92/92 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: docs/COMPARISON.md
- | PMC13762694 | 13/13 | 0/1 | 13/13 | 0/1 | 13/13 | 90/91 | 13/13 | 90/91 |  
  from: data/raw/llm_runs_scratchpad_90a43036/llm_sealed, data/processed/corpus.parquet, data/raw/llm_runs_scratchpad_90a43036/pool_sealed; public: docs/COMPARISON.md
- On 24 further new reviews, recall with the first prompt was 88.6% (225 of 254), and 98.8% (251 of 254; specificity 61.1%) when a record was excluded only if both of two prompts rejected it.  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: journal-issue1/04-synthesis-screener/manuscript.md
- | 1 | 14 | 885 | 155 | 135 | 87.1 (80.9 to 91.5) | 70.4 | 152 | 60.0 |  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: journal-issue1/04-synthesis-screener/manuscript.md
- | 2 | 6 | 579 | 67 | 65 | 97.0 (89.8 to 99.2) | 73.4 | 67 | 57.0 |  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: journal-issue1/04-synthesis-screener/manuscript.md
- | 3 (large searches) | 4 | 354 | 32 | 25 | 78.1 (61.2 to 89.0) | 81.1 | 32 | 69.9 |  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: journal-issue1/04-synthesis-screener/manuscript.md
- | All | 24 | 1,818 | 254 | 225 | 88.6 (84.1 to 91.9) | 73.6 | 251 | 61.1 |  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: journal-issue1/04-synthesis-screener/manuscript.md
- | All, without three suspect batches | 22 | 1,741 | 240 | 225 | 93.8 (89.9 to 96.2) | 72.5 | 237 | 61.2 |  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: journal-issue1/04-synthesis-screener/manuscript.md
- (bootstrap over the 24 reviews 78.7% to 95.9%)  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: journal-issue1/04-synthesis-screener/manuscript.md
- three batches (77 records from two reviews) had no first-prompt score above 8 and held 14 included studies  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: docs/COMPARISON.md
- A small batch in set 3 (8 records, highest score 12) held one included study  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: README.md
- kept 251 of 254 (98.8%; Wilson 96.6% to 99.6%), but excluded only 61.1% of other records.  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: journal-issue1/04-synthesis-screener/manuscript.md
- In sets 2 and 3 it kept all 99 included studies (lower Wilson limit 96.3%).  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: journal-issue1/04-synthesis-screener/manuscript.md
- both prompts would have kept 31 of 32 in set 3 (specificity 70.8%)  
  from: data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: journal-issue1/04-synthesis-screener/manuscript.md
- (38.9% of those sampled: 37.1%, 38.5% and 43.3% in sets 1 to 3)  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: journal-issue1/04-synthesis-screener/manuscript.md
- **Set 1:** 14 drug reviews  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: README.md
- **Set 2:** 6 reviews of devices  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: README.md
- 30.1% of the sample (15.5% to 50.8% by review)  
  from: data/raw/llm_runs_scratchpad_90a43036/real_search; public: journal-issue1/04-synthesis-screener/manuscript.md
- (27.5%, 23.8% and 26.2% of those sampled, including any that could not be retrieved)  
  from: data/raw/llm_runs_scratchpad_90a43036/pool_sealed, data/raw/llm_runs_scratchpad_90a43036/fresh_A, data/raw/llm_runs_scratchpad_90a43036/pmc_strict; public: journal-issue1/04-synthesis-screener/manuscript.md
- the median would be about 53 minutes (four of seven within one hour); if instead every record of the removed types had to be read, it would be about 237 minutes (one of seven).  
  from: data/raw/llm_runs_scratchpad_90a43036/real_search; public: journal-issue1/04-synthesis-screener/manuscript.md
- the first prompt kept 88.6% of included studies, or 93.8% without three batches  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: journal-issue1/04-synthesis-screener/manuscript.md
- A second prompt raised recall on them to 98.8%  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: README.md
- specificity was 73.6% with one prompt and 61.1% with two  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: journal-issue1/04-synthesis-screener/manuscript.md
- On 24 further new reviews: first prompt 88.6%, or 93.8% without three suspect batches; both prompts 98.8%.  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: journal-issue1/04-synthesis-screener/manuscript.md
- After runs A to E, the model scored 24 further reviews  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: README.md
- None of the 24 had been screened before.  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B; public: README.md
- and run C fell to about 92%. On 24 further new reviews  
  from: data/raw/llm_runs_scratchpad_90a43036/u_A, data/raw/llm_runs_scratchpad_90a43036/u_B, data/raw/llm_runs_scratchpad_90a43036/u2_A, data/raw/llm_runs_scratchpad_90a43036/u2_B, data/raw/llm_runs_scratchpad_90a43036/ab4_A, data/raw/llm_runs_scratchpad_90a43036/ab4_B, data/raw/llm_runs_scratchpad_90a43036/fresh_A; public: docs/COMPARISON.md
