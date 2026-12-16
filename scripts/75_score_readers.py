"""Score the two readers' answer files by the rule fixed in docs/disputed_records_judging.md (amendment 2026-12-16).
A dropped record is a real loss if either reader marks include or unsure; it is not only if both mark exclude.
Usage: python scripts/75_score_readers.py <answers_A.csv> <answers_B.csv> [--key data/raw/hf_judge/key.csv]
Prints counts and item numbers only (no reader names, titles or notes)."""
import argparse, csv
from pathlib import Path

R = Path(__file__).resolve().parents[1]
DECISIONS = {"include", "unsure", "exclude"}


def rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def answers(path, key):
    """item -> decision; refuses a file that does not answer every key item exactly once."""
    out = {}
    for r in rows(path):
        item, _, pmid = r["record_id"].partition("-")
        if r["batch"] != "set1" or item not in key or key[item]["pmid"] != pmid:
            raise ValueError(f"row does not match the answer key: {r['batch']} {r['record_id']}")
        if item in out:
            raise ValueError(f"item {item} answered twice")
        if r["decision"] not in DECISIONS:
            raise ValueError(f"item {item}: unknown decision {r['decision']!r}")
        out[item] = r["decision"]
    missing = sorted(set(key) - set(out), key=int)
    if missing:
        raise ValueError(f"unanswered items: {', '.join(missing)}")
    return out


def score(a, b, key):
    dropped = [i for i in key if key[i]["group"] == "dropped"]
    controls = [i for i in key if i not in dropped]
    lost = [i for i in dropped if a[i] != "exclude" or b[i] != "exclude"]
    by_source = {}
    for i in dropped:
        n = by_source.setdefault(key[i]["source"], [0, 0])
        n[0] += i in lost
        n[1] += 1
    # A control's reference label is "include" unless reviewer D's control came from a non-included record.
    # "unsure" counts as keep, as it does for dropped records.
    agree = {name: sum((x[i] != "exclude") == (key[i]["group"] != "control_D_dropped_nonincluded") for i in controls)
             for name, x in (("A", a), ("B", b))}
    return dict(dropped=len(dropped), real_losses=sorted(lost, key=int), by_source=by_source,
                same_answer=sum(a[i] == b[i] for i in key), same_keep_or_exclude=sum((a[i] == "exclude") == (b[i] == "exclude") for i in key),
                items=len(key), controls=len(controls), control_agreement=agree)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("a")
    ap.add_argument("b")
    ap.add_argument("--key", default=R / "data/raw/hf_judge/key.csv")
    args = ap.parse_args()
    if Path(args.a).read_bytes() == Path(args.b).read_bytes():
        raise ValueError("the two answer files are identical: is this one reader twice?")
    key = {r["item"]: r for r in rows(args.key)}
    s = score(answers(args.a, key), answers(args.b, key), key)
    print(f"Real losses: {len(s['real_losses'])} of {s['dropped']} dropped records (items {', '.join(s['real_losses']) or 'none'})")
    for src, (l, n) in sorted(s["by_source"].items()):
        print(f"  {src}: {l} of {n}")
    print(f"Readers: same answer on {s['same_answer']} of {s['items']}; same keep-or-exclude on {s['same_keep_or_exclude']} of {s['items']}")
    for name, n in s["control_agreement"].items():
        print(f"Reader {name} agrees with the reference label on {n} of {s['controls']} controls")


if __name__ == "__main__":
    main()
