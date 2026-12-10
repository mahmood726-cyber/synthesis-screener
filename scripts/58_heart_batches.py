"""Pre-registration AI: sample the Cochrane heart test set and write blind batches.
Usage: python scripts/58_heart_batches.py   -> data/raw/heart_run/in_NN.jsonl (line 1 criteria) and data/raw/heart_key/key.csv"""
import json, sys, zipfile
from pathlib import Path
import numpy as np, pandas as pd

ROOT = Path(__file__).resolve().parents[1]
ZIP = ROOT / "data/raw/cochrane_chan2025/20240827_Systematic_Review_Data.zip"
SET = sys.argv[1] if len(sys.argv) > 1 else "1"       # "1" = pre-registration AI; "2" = AK (disjoint reviews, seed 1)
SFX = "" if SET == "1" else SET
RUN, KEY = ROOT / f"data/raw/heart_run{SFX}", ROOT / f"data/raw/heart_key{SFX}"
N_REVIEWS, PER_REVIEW, PER_FILE, SEED = 40, 50, 25, int(SET) - 1


def text(x):
    return "" if pd.isna(x) else str(x)


def main():
    h = pd.read_csv(zipfile.ZipFile(ZIP).open("20240827_heart_test_set.csv"))
    ok = h[h.Selection_criteria.fillna("").str.contains("randomi", case=False)]
    urls = sorted(ok.Review_URL.unique())
    if SET != "1":                                   # disjoint from the reviews already scored
        used = set(pd.read_csv(ROOT / "data/raw/heart_key/key.csv").review)
        urls = [u for u in urls if u not in used]; assert len(urls) + len(used) == len(set(ok.Review_URL)), "used reviews not all found"
    urls = np.array(urls)
    rng = np.random.default_rng(SEED)
    pick = rng.choice(urls, size=N_REVIEWS, replace=False)
    assert not RUN.exists(), f"{RUN} exists; refusing to overwrite a run"
    RUN.mkdir(parents=True); KEY.mkdir(parents=True, exist_ok=True)
    rows, k, n = [], 0, 0
    for url in pick:
        g = ok[ok.Review_URL == url]
        g = g.iloc[rng.permutation(len(g))[:PER_REVIEW]]
        head = g.iloc[0]
        crit = f"REVIEW TITLE: {text(head.Review_Title)}\nObjective: {text(head.Objective)}\nSelection criteria: {text(head.Selection_criteria)}"
        for c0 in range(0, len(g), PER_FILE):
            lines = [json.dumps(dict(criteria=crit), ensure_ascii=False)]
            for x in g.iloc[c0:c0 + PER_FILE].itertuples():
                n += 1; rid = f"r{n:04d}"
                lines.append(json.dumps(dict(pmid=rid, title=text(x.Title), abstract=text(x.Abstract_clean)[:2500]), ensure_ascii=False))
                rows.append(dict(id=rid, review=url, batch=k, label=float(x.label)))
            (RUN / f"in_{k:02d}.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")
            k += 1
    pd.DataFrame(rows).to_csv(KEY / "key.csv", index=False)
    print(f"eligible reviews {len(urls)}; sampled {N_REVIEWS}; records {n}; batches {k}")
    sizes = [(RUN / f"in_{i:02d}.jsonl").stat().st_size for i in range(k)]
    print("batch KB", min(sizes) // 1000, "to", max(sizes) // 1000)


if __name__ == "__main__":
    main()
