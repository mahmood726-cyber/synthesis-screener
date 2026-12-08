"""Pre-registration AE: certified hypergeometric stopping on the scored pools.
Usage: python scripts/54_certified_stop_sim.py <llm_runs_dir> [--reps 2000]   Writes outputs/ae_report.json."""
import importlib.util, json, sys
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from cardiotitan.stopping import random_stop, ranked_stop  # noqa: E402

_spec = importlib.util.spec_from_file_location("s51", ROOT / "scripts/51_active_learning_sim.py")
s51 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(s51)   # reuses its loader (and its utf-8 stdout)

TAGS, TARGETS, K_RUN, THR, V_BAR, U_BAR = ("u", "u2", "ab4"), (0.95, 0.98), 75, 25, 0.065, 0.10


def ranked_positions(score, y, mult, rng):
    """1-based places of the includes when reading by descending score, ties shuffled among all replicates."""
    out, before = [], 0
    for s in np.unique(score)[::-1]:
        m = score == s; size = int(mult[m].sum()); npos = int(y[m].sum())
        if npos: out += sorted((before + 1 + rng.choice(size, npos, replace=False)).tolist())
        before += size
    return out


def draw(N, m, rng):
    return sorted((1 + rng.choice(N, m, replace=False)).tolist()) if m else []


def after_run(positions, total):
    """Records read and includes found when stopping after K_RUN consecutive non-includes."""
    last = found = 0
    for p in positions:
        if p - last - 1 >= K_RUN: break
        last = p; found += 1
    return min(total, last + K_RUN), found


def main(runs, reps):
    reviews = []
    for tag in TAGS:
        d, sv = s51.load(runs, tag)
        for rid, g in d.groupby("rid"):
            s = sv.loc[rid]; y = g.label.to_numpy(); nneg = int((y == 0).sum())
            w = max(1, int(round(max(0, int(s.hits) - int(s.n_retrieved)) / max(1, nneg))))
            reviews.append(dict(rid=rid, tag=tag, y=y, mult=np.where(y == 1, 1, w), score=(g.A + g.B).to_numpy(float),
                                kept=((g.A >= THR) | (g.B >= THR)).to_numpy()))
    report = {}
    for policy in ("P1", "P2", "P3"):
        for target in TARGETS:
            rng = np.random.default_rng(0); per = []
            for r in reviews:
                y, mult, kept = r["y"], r["mult"], r["kept"]; total, ninc = int(mult.sum()), int(y.sum())
                reads = found = missed = 0
                for _ in range(reps):
                    if policy == "P3":
                        n, f = ranked_stop(total, ranked_positions(r["score"], y, mult, rng), target)
                    else:
                        if policy == "P1":
                            first, r_al = int(mult[kept].sum()), int(y[kept].sum())
                        else:
                            first, r_al = after_run(ranked_positions(r["score"], y, mult, rng), total)
                        rest = total - first
                        n_s, f = random_stop(rest, draw(rest, ninc - r_al, rng), r_al, target) if rest else (0, r_al)
                        n = first + n_s
                    reads += n; found += f; missed += f / ninc < target - 1e-12
                per.append(dict(rid=r["rid"], tag=r["tag"], includes=ninc, hits=total, reads=reads / reps, found=found / reps,
                                share=reads / reps / total, miss_rate=missed / reps))
            share = sum(p["reads"] for p in per) / sum(p["hits"] for p in per)
            recall = sum(p["found"] for p in per) / sum(p["includes"] for p in per)
            worst = max(p["miss_rate"] for p in per)
            report[f"{policy}_{target}"] = dict(recall=recall, share=share, median_review_share=float(np.median([p["share"] for p in per])),
                                               worst_miss_rate=worst, reviews_over_bar=sum(p["miss_rate"] > V_BAR for p in per),
                                               V_pass=bool(worst <= V_BAR), U_pass=bool(share <= U_BAR), per_review=per)
            v = report[f"{policy}_{target}"]
            print(f"{policy} T={target}: recall {recall:.4f}  share of hits read {share:.3f} (median review {v['median_review_share']:.3f})  "
                  f"worst miss rate {worst:.3f} ({v['reviews_over_bar']} reviews over)  V {'pass' if v['V_pass'] else 'FAIL'}  U {'pass' if v['U_pass'] else 'FAIL'}")
    inc = [int(r["y"].sum()) for r in reviews]
    print(f"reviews {len(reviews)}, includes {sum(inc)}, median per review {np.median(inc)}, reviews with < 19 includes {sum(i < 19 for i in inc)}")
    both = sum(int(r["mult"][r["kept"]].sum()) for r in reviews) / sum(int(r["mult"].sum()) for r in reviews)
    print(f"both-low rule alone: share read {both:.3f}, includes lost {sum(int(r['y'][~r['kept']].sum()) for r in reviews)}")
    (ROOT / "outputs/ae_report.json").write_text(json.dumps(report, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve(), int(sys.argv[sys.argv.index("--reps") + 1]) if "--reps" in sys.argv else 2000)
