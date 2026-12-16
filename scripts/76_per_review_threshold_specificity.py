"""Post hoc, no new AI calls. Usage: python scripts/76_per_review_threshold_specificity.py
Our stored scores, measured the way TITAN-SR's evaluate.py measures 'specificity at 99% recall':
threshold picked per review from that review's own labels; reviews with <2 positives or no negatives skipped; median."""
import json, math, sys
from pathlib import Path
import numpy as np, pandas as pd
R = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(R / "src"))
from cardiotitan.runscores import load_run_scores
S = R / "data/raw/llm_runs_scratchpad_90a43036"
out = {}
for name, d in (("A topic pools", "llm_sealed"), ("B realistic pools", "pool_sealed")):
    key = pd.read_csv(S / d / "key_DO_NOT_READ.csv", dtype={"pmid": str})
    m = key.merge(load_run_scores(S / d, key), on=["rid", "pmid"], how="left")
    assert m.s.notna().all()
    spec, rows, sizes = [], 0, []
    for rid, g in m.groupby("rid"):
        pos = np.sort(g[g.label == 1].s.to_numpy())[::-1]; neg = g[g.label == 0].s.to_numpy()
        if len(pos) < 2 or len(neg) == 0: continue
        thr = pos[math.ceil(0.99 * len(pos)) - 1]
        spec.append(float((neg < thr).mean())); sizes.append(len(pos))
    spec = np.array(spec); rng = np.random.default_rng(0)
    boot = np.median(spec[rng.integers(0, len(spec), (5000, len(spec)))], axis=1)
    out[name] = dict(reviews=len(spec), median_specificity=round(float(np.median(spec)), 4), ci95=[round(float(np.quantile(boot, q)), 4) for q in (0.025, 0.975)],
                     mean_specificity=round(float(spec.mean()), 4), min_specificity=round(float(spec.min()), 4), most_includes_in_a_review=max(sizes))
    print(f"{name}: reviews {len(spec)}, median spec {np.median(spec):.3f} (95% {np.quantile(boot,.025):.3f}-{np.quantile(boot,.975):.3f}), "
          f"mean {spec.mean():.3f}, min {spec.min():.3f}; most includes in one review {max(sizes)}")
(R / "outputs/per_review_threshold_specificity.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
