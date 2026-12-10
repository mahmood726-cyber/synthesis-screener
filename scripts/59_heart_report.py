"""Pre-registration AI report. Fails closed unless every sampled record has exactly one valid score.
Usage: python scripts/59_heart_report.py   Writes outputs/ai_heart_report.json (ids and counts only, no record text)."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SET = sys.argv[1] if len(sys.argv) > 1 else "1"       # "1", "2", or "pooled" (1+2)
SFX = {"1": "", "2": "2", "pooled": ""}[SET]
RUN, KEY = ROOT / f"data/raw/heart_run{SFX}", ROOT / f"data/raw/heart_key{SFX}/key.csv"
THR, BOOT = 25, 5000
PAPER = {1.0: 0.9689, 0.5: 0.7564, 0.0: 0.0680}                    # Chan et al. 2025, Table 2, relevance model, heart set


def load(run=None, keyf=None):
    run = run or RUN; key = pd.read_csv(keyf or KEY); scores, reasons = {}, {}
    for k, g in key.groupby("batch"):
        out = json.loads((run / f"out_{k:02d}.json").read_text(encoding="utf-8"))
        assert set(out) == set(g.id), f"batch {k}: missing {sorted(set(g.id) - set(out))[:5]}, extra {sorted(set(out) - set(g.id))[:5]}"
        for i, v in out.items():
            s = v[0]
            assert isinstance(s, (int, float)) and not isinstance(s, bool) and 0 <= s <= 100, f"batch {k} {i}: bad score {s!r}"
            scores[i] = s; reasons[i] = str(v[1]) if len(v) > 1 else ""
    key["score"] = key.id.map(scores); key["reason"] = key.id.map(reasons)
    assert key.score.notna().all()
    return key


def main():
    if SET == "pooled":
        d = pd.concat([load(), load(ROOT / "data/raw/heart_run2", ROOT / "data/raw/heart_key2/key.csv")], ignore_index=True)
    else:
        d = load()
    d["kept"] = d.score >= THR
    reviews = d.review.unique(); rng = np.random.default_rng(0)
    out = dict(records=len(d), reviews=len(reviews), threshold=THR)
    for lab, name in ((1.0, "included"), (0.5, "excluded_after_full_text"), (0.0, "other_cited")):
        g = d[d.label == lab]
        n = g.groupby("review").size().reindex(reviews, fill_value=0).to_numpy()
        k = g.groupby("review").kept.sum().reindex(reviews, fill_value=0).to_numpy()
        draws = rng.integers(0, len(reviews), (BOOT, len(reviews)))
        boot = k[draws].sum(1) / np.maximum(1, n[draws].sum(1))
        out[name] = dict(n=int(len(g)), kept=int(g.kept.sum()), share=float(g.kept.mean()), ci95=[float(np.quantile(boot, 0.025)), float(np.quantile(boot, 0.975))],
                         paper=PAPER[lab], reviews_with_any=int((n > 0).sum()), reviews_keeping_all=int(((n > 0) & (k == n)).sum()))
    inc = out["included"]
    out["H1_pass"] = bool(inc["share"] >= PAPER[1.0]); out["H2_pass"] = bool(inc["share"] >= 0.98)
    miss = d[(d.label == 1) & ~d.kept]
    out["missed_includes"] = [dict(id=r.id, review=r.review.split("/doi/")[1].split("/")[1], score=r.score, reason=r.reason) for r in miss.itertuples()]
    out["sweep_included_kept"] = {str(t): float((d[d.label == 1].score >= t).mean()) for t in (5, 10, 20, 25, 30, 50)}
    out["distinct_reason_share"] = float(d.reason.nunique() / len(d))
    (ROOT / ("outputs/" + {"1": "ai_heart_report.json", "2": "ak_heart_report.json", "pooled": "ak_pooled_heart_report.json"}[SET])).write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "missed_includes"}, indent=1))
    for m in out["missed_includes"]:
        print(m)


if __name__ == "__main__":
    main()
