"""Scoring rule for the two outside readers, on made-up answers."""
import csv
import importlib.util
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location("score_readers", Path(__file__).resolve().parents[1] / "scripts/75_score_readers.py")
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)

KEY = {str(n): {"item": str(n), "pmid": str(100 + n), "source": "AL", "group": g}
       for n, g in enumerate(["dropped"] * 4 + ["control_D_kept_included", "control_D_dropped_nonincluded"], 1)}


def write(path, decisions, batch="set1"):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["batch", "record_id", "decision"])
        for i, d in decisions.items():
            w.writerow([batch, f"{i}-{KEY[i]['pmid']}", d])
    return path


def full(*d):
    return dict(zip(KEY, d))


def test_either_reader_is_enough_and_both_exclude_is_not_a_loss():
    a = full("include", "exclude", "exclude", "exclude", "include", "exclude")
    b = full("exclude", "unsure", "include", "exclude", "unsure", "include")
    s = S.score(a, b, KEY)
    assert s["real_losses"] == ["1", "2", "3"]
    assert s["by_source"] == {"AL": [3, 4]}
    assert s["control_agreement"] == {"A": 2, "B": 1}
    assert (s["same_answer"], s["same_keep_or_exclude"]) == (1, 2)


def test_complete_file_is_read(tmp_path):
    d = full(*["exclude"] * 6)
    assert S.answers(write(tmp_path / "a.csv", d), KEY) == d


@pytest.mark.parametrize("change, message", [
    (lambda d: d.pop("2"), "unanswered items: 2"),
    (lambda d: d.update({"3": "maybe"}), "unknown decision"),
])
def test_bad_files_are_refused(tmp_path, change, message):
    d = full(*["exclude"] * 6)
    change(d)
    with pytest.raises(ValueError, match=message):
        S.answers(write(tmp_path / "a.csv", d), KEY)


def test_other_batch_is_refused(tmp_path):
    with pytest.raises(ValueError, match="does not match"):
        S.answers(write(tmp_path / "a.csv", full(*["exclude"] * 6), batch="set2"), KEY)
