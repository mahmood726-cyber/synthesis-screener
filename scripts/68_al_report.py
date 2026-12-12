"""Pre-registration AL report. Rule X = rule U (A<25 and B<25) plus exclude if reviewer D < 25 on records with registry or OA-Methods evidence.
Usage: python scripts/68_al_report.py  (needs data/raw/evid2_key/band.csv, data/raw/evid2_run/{in,out}_NN, outputs/al_coverage.json). Writes outputs/al_report.json."""
import json
from pathlib import Path
import pandas as pd

R = Path(__file__).resolve().parents[1]
key = pd.read_csv(R / "data/raw/evid2_key/band.csv"); cov = json.loads((R / "outputs/al_coverage.json").read_text(encoding="utf-8"))
D, tier = {}, {}
for f in sorted((R / "data/raw/evid2_run").glob("in_*.jsonl")):
    ids = []
    for line in f.read_text(encoding="utf-8").splitlines()[1:]:
        x = json.loads(line); ids.append(x["id"]); e = x["evidence"]
        tier[x["id"]] = "registry+methods" if len(e) == 2 else ("registry" if "registry" in e else "methods")
    out = json.loads(f.with_name(f.name.replace("in_", "out_").replace(".jsonl", ".json")).read_text(encoding="utf-8"))
    assert set(out) == set(ids), f"key mismatch in {f.name}"
    D.update({i: int(v[0]) for i, v in out.items()})
assert set(D) == set(key.id) and len(key) == cov["in_band"], "scored set differs from the key"
key["D"] = key.id.map(D); key["tier"] = key.id.map(tier); key["drop"] = key.D < 25
lost = key[key["drop"] & (key.label == 1)]
n, inc, ku, ki = cov["pool_records"], cov["pool_includes"], cov["kept_by_U"], cov["kept_includes"]
drop = int(key["drop"].sum()); kx, kxi = ku - drop, ki - len(lost)
rel = drop / ku
out = dict(scored=len(key), D_excluded=drop, D_excluded_includes=len(lost), lost_includes_not_flagged=int((~lost.flag_nonma.astype(bool)).sum()),
           lost=[dict(id=r.id, D=int(r.D), tier=r.tier) for r in lost.itertuples()],
           U=dict(kept=ku, pool_share=ku / n, includes_kept=ki, reads_per_include=ku / ki), X=dict(kept=kx, pool_share=kx / n, includes_kept=kxi, reads_per_include=kx / kxi),
           relative_fall_in_share=rel, pool_includes=inc,
           by_tier={t: dict(records=len(g), includes=int(g.label.sum()), excluded=int(g["drop"].sum()), excluded_includes=int((g["drop"] & (g.label == 1)).sum())) for t, g in key.groupby("tier")})
out["adopted"] = out["lost_includes_not_flagged"] == 0 and rel >= 0.10
(R / "outputs/al_report.json").write_text(json.dumps(out, indent=1), encoding="utf-8"); print(json.dumps(out, indent=1))
