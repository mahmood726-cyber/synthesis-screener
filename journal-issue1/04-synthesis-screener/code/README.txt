Standalone screener paper (12 December 2026).

  python -X utf8 compute.py            -> ../results/values.json   (reads the screener project folder, read only; includes Table 5 and the run E bounds)
  python -X utf8 verify_references.py  -> ../results/reference_check.json, cited_numbers.json  (network)
  python -X utf8 verify_numbers.py     -> exit 0 with 0 mismatches; writes ../results/provenance.md
  python -X utf8 make_figure2.py
  python -X utf8 build_docx.py ../manuscript.md

compute.py needs the stored model outputs and record pools, which are not public. The other scripts here
(rescore_*, pooled_*, counts_by_run, run_characteristics, appendix2_registered) are the earlier one-off versions.
