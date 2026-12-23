"""Write results/table3_sources.md: for each row of Table 3, the source file in the screener project folder and the
line(s) in it that state the figure (regex search; first match per pattern). Evidence class: R/C/U as in the paper.
Usage: python -X utf8 table3_sources.py [screener_dir]"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
ARGS = [a for a in sys.argv[1:] if not a.startswith("-")]
SCR = Path(ARGS[0]) if ARGS else HERE.parents[3] / "cardio-titan"
COMP = "docs/COMPARISON.md"
ROWS = [
    ("Two prompts plus an adjudicating model, real-search pools", "U", COMP, [r"96\.7% \(95% CI 90\.8-98\.9%\)\*\* \| \*\*5\.6%"]),
    ("Revised version of the adjudicator approach, on new pools", "U", COMP, [r"93\.97% \(88\.1-97\.0%\)\*\* \| \*\*2\.6%"]),
    ("Trial registry as a screening source", "U", COMP, [r"69/96 validated included NCTs"]),
    ("Exclude only if both prompts score below 25; 14 new drug reviews (set 1)", "R and C", COMP, [r"exclude iff both < 25", r"14 mined, never-used drug reviews"]),
    ("Opus as third reviewer on borderline records", "U", COMP, [r"Opus"]),
    ("Read in score order, stop after 75 records; 6 reviews (set 2)", "U", COMP, [r"Stop after 75 consecutive", r"100% \(67/67\) \| 0 \| 39\.7%"]),
    ("Same rule on 4 large searches (set 3)", "U", COMP, [r"recall 62\.5% \(20 of 32\), share 2\.3%"]),
    ("Active learning on top of the scores", "U", COMP, [r"[Aa]ctive learning"]),
    ("Previous review's list to narrow the search", "R", "outputs/ad_report.json", [r"recoverable"]),
    ("Third reviewer with registry or full-text evidence", "R", "outputs/al_report.json", [r"D_excluded_includes|excluded_includes"]),
]
out = ["# Table 3: source lines per row", "",
       "Evidence class: R, report file read by code in this package; C, recomputed from stored outputs; U, unverified summary (line copied from the project's comparison document, not recalculated).",
       "Paths are relative to the screener project folder, which is not part of this package. A row with no matching line is stated as such.", ""]
for label, cls, rel, pats in ROWS:
    out.append(f"## {label} (class {cls})")
    f = SCR / rel
    if not f.exists():
        out.append(f"- {rel}: FILE NOT FOUND")
        out.append("")
        continue
    lines = f.read_text(encoding="utf-8", errors="replace").splitlines()
    for p in pats:
        hit = next(((i + 1, l) for i, l in enumerate(lines) if re.search(p, l)), None)
        if hit:
            out.append(f"- {rel}:{hit[0]}: `{hit[1].strip()[:300]}`")
        else:
            out.append(f"- {rel}: no line matches `{p}`")
    out.append("")
(HERE.parent / "results" / "table3_sources.md").write_text("\n".join(out), encoding="utf-8")
print("wrote results/table3_sources.md")
