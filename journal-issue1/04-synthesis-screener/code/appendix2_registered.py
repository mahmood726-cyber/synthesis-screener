# Registered per-review counts for runs A and B from the project's saved reports (not rescored).
# Usage: python -X utf8 appendix2_registered.py <path to cardio-titan>/outputs
import json, sys
from pathlib import Path
o = Path(sys.argv[1])
a = json.load(open(o / "sealed_llm_report.json", encoding="utf-8"))["faithful_primary"]["thr25"]["reviews"]
b = {r["review_id"]: r for r in json.load(open(o / "sealed_realistic_report.json", encoding="utf-8"))["per_review"]}
for r in a:
    q = b[r["review_id"]]; nb = q["n"] - q["n_pos"]
    print(f"| {r['review_id']} | {r['n_pos']-r['missed']}/{r['n_pos']} | {round(r['spec']*r['n_neg_sampled'])}/{r['n_neg_sampled']} | {q['n_pos']-q['missed']}/{q['n_pos']} | {round(q['spec']*nb)}/{nb} |")
