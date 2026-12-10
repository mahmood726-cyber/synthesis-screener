Post hoc scoring scripts used for the manuscript. Run them on a COPY of the synthesis-screener working folder
that holds the stored model outputs under data/raw/runs/ (these are not in the public repository).
rescore_runs_A_B.py writes corrected_AB.json into the folder given.

  python -X utf8 rescore_runs_A_B.py <copy>
  python -X utf8 pooled_posthoc.py <copy>
  python -X utf8 counts_by_run.py <copy> pooled_posthoc.py

Requires pandas, numpy, scipy, pyarrow.

Round 2 additions (10 Dec 2026), same working-copy convention:
  python -X utf8 rescore_dev_cutoff.py <copy>            (needs data/raw/runs/llm_dev, as a copy of the dev run folder)
  python -X utf8 pooled_unique.py <copy> pooled_posthoc.py
  python -X utf8 run_characteristics.py <copy> pooled_posthoc.py
  python -X utf8 appendix2_registered.py <repo>/outputs   (reads sealed_llm_report.json, sealed_realistic_report.json; read-only)
  python -X utf8 build_docx.py ../manuscript.md           (manuscript.docx from manuscript.md)
