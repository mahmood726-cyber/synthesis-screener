"""Blind sheet to judge whether the screener is too strict on the Cochrane heart set.
30 random records the review authors read in full but the screener rejected, mixed with 10 the screener kept (so the judge
cannot assume every record was rejected). Writes sheet + app to data/raw/heart_adjud (gitignored) and the key to
data/raw/heart_key. Usage: python scripts/61_heart_strictness_sheet.py"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data/raw/heart_adjud"


def main():
    spec = importlib.util.spec_from_file_location("s59", ROOT / "scripts/59_heart_report.py")
    s59 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(s59)
    d = s59.load()
    full_text = d[d.label == 0.5]
    rng = np.random.default_rng(0)
    pick = []
    for group, n in ((full_text[full_text.score < 25], 30), (full_text[full_text.score >= 25], 10)):
        pick += list(rng.choice(sorted(group.id), size=n, replace=False))
    pick = [str(x) for x in rng.permutation(pick)]

    records = {}
    for path in sorted((ROOT / "data/raw/heart_run").glob("in_*.jsonl")):
        lines = path.read_text(encoding="utf-8").splitlines()
        criteria = json.loads(lines[0])["criteria"]
        for line in lines[1:]:
            r = json.loads(line)
            records[r["pmid"]] = (criteria, r["title"], r["abstract"])

    OUT.mkdir(parents=True, exist_ok=True)
    sheet, app = OUT / "sheet.csv", OUT / "judge_heart_40.html"
    pd.DataFrame([dict(id=i, review_criteria=records[i][0], trial_title=records[i][1], trial_abstract=records[i][2]) for i in pick]).to_csv(sheet, index=False)
    rejected = set(d[(d.label == 0.5) & (d.score < 25)].id)
    pd.DataFrame([dict(id=i, screener_rejected=i in rejected) for i in pick]).to_csv(ROOT / "data/raw/heart_key/strictness_key.csv", index=False)
    subprocess.run([sys.executable, str(ROOT / "scripts/27_build_adjudication_app.py"), str(sheet), str(app)], check=True)


if __name__ == "__main__":
    main()
