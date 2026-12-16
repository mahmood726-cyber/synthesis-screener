import json
import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from cardiotitan.runscores import load_run_scores  # noqa: E402


def _batch(d, i, pmids, scores, prefix=""):
    (d / f"in_{i}.json").write_text(json.dumps(dict(criteria="c", records=[dict(pmid=p) for p in pmids])), encoding="utf-8")
    (d / f"{prefix}out_{i}.json").write_text(json.dumps({p: [s, "r"] for p, s in zip(pmids, scores)}), encoding="utf-8")


KEY = pd.DataFrame(dict(rid=["A", "A", "B", "B"], pmid=["1", "2", "1", "3"], label=[1, 0, 0, 1]))


def test_shared_pmid_keeps_one_score_per_review(tmp_path):
    _batch(tmp_path, "00", ["1", "2"], [90, 5])
    _batch(tmp_path, "01", ["1", "3"], [3, 80])
    m = KEY.merge(load_run_scores(tmp_path, KEY), on=["rid", "pmid"]).set_index(["rid", "pmid"]).s
    assert m[("A", "1")] == 90 and m[("B", "1")] == 3      # the later batch must not overwrite review A's score


def test_override_prefix_replaces_only_that_batch(tmp_path):
    _batch(tmp_path, "00", ["1", "2"], [90, 5])
    _batch(tmp_path, "01", ["1", "3"], [3, 80])
    (tmp_path / "trunc_out_01.json").write_text(json.dumps({"1": [7, "r"], "3": [60, "r"]}), encoding="utf-8")
    s = load_run_scores(tmp_path, KEY, override_prefix="trunc_").set_index(["rid", "pmid"]).s
    assert s[("A", "1")] == 90 and s[("B", "1")] == 7 and s[("B", "3")] == 60


def test_ambiguous_batch_fails_closed(tmp_path):
    _batch(tmp_path, "00", ["1"], [90])                    # both reviews hold PMID 1
    with pytest.raises(ValueError):
        load_run_scores(tmp_path, KEY)
