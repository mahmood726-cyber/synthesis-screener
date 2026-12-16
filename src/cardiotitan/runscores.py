"""Join stored screener outputs to their batch's review, keyed on (review, PMID).

The same PMID can be screened for several reviews, each against different criteria. Merging outputs by PMID alone let
the later batch overwrite the earlier one."""
import json
import re
from pathlib import Path

import pandas as pd


def load_run_scores(d, key, override_prefix=None):
    """DataFrame(rid, pmid, s) from <d>/out_NN.json, each batch tied to the one review in `key` that holds all of in_NN.json.
    `override_prefix` (e.g. "trunc_") uses <prefix>out_NN.json instead of out_NN.json where that file exists.
    Raises ValueError when a batch cannot be tied to exactly one review."""
    d = Path(d)
    by_rid = {rid: set(g.pmid) for rid, g in key.groupby("rid")}
    rows = []
    for f in sorted(d.glob("out_*.json")):
        i = re.fullmatch(r"out_(\d+)", f.stem).group(1)
        if override_prefix and (d / f"{override_prefix}{f.name}").exists():
            f = d / f"{override_prefix}{f.name}"
        pm = {str(r["pmid"]) for r in json.loads((d / f"in_{i}.json").read_text(encoding="utf-8"))["records"]}
        owners = [rid for rid, s in by_rid.items() if pm <= s]
        if len(owners) != 1:
            raise ValueError(f"batch {i}: {len(owners)} reviews hold all of its records, expected exactly 1")
        out = json.loads(f.read_text(encoding="utf-8"))
        extra = {str(k) for k in out} - pm
        if extra:
            raise ValueError(f"{f.name}: scores for records not in the batch: {sorted(extra)[:5]}")
        rows += [(owners[0], str(k), float(v[0] if isinstance(v, list) else v)) for k, v in out.items()]
    df = pd.DataFrame(rows, columns=["rid", "pmid", "s"])
    if df.duplicated(["rid", "pmid"]).any():
        raise ValueError("a (review, PMID) pair was scored twice")
    return df
