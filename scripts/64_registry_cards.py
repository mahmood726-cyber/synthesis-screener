"""Build CT.gov cards for the 40 strictness-sheet records (offline; reads files written by the linkage probes in advice/).
Inputs: advice/link40.csv (title->PMID, PubMed/text NCTs), link40_api.csv (CT.gov citation type per NCT/PMID), cards_raw.json (CT.gov API payloads).
Output: advice/cards.json {id: {status, reason, nct?, link_class?, card?}}.  Usage: python scripts/64_registry_cards.py"""
import ast, json, sys
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from cardiotitan import pubmed, registry_link as rl  # noqa: E402

A = ROOT / "data/raw/heart_adjud/advice"


def main():
    link = pd.read_csv(A / "link40.csv", dtype=str).fillna("")
    api = pd.read_csv(A / "link40_api.csv", dtype=str).fillna("")
    raw = json.loads((A / "cards_raw.json").read_text(encoding="utf-8"))
    cache = pubmed.Cache(ROOT / "data/raw" / pubmed.CACHE_FILE)
    recs = pubmed.fetch_records([p for p in link.pmid if p], cache)
    out, tally = {}, {}
    for r in link.itertuples():
        pub = int(recs[r.pmid]["year"]) if r.pmid in recs and str(recs[r.pmid]["year"]).isdigit() else None
        best = None
        for n in ast.literal_eval(r.linked):
            c = rl.card(raw[n]); types = [t for t in api[(api.id == r.id) & (api.nct == n)].ref_type_for_this_pmid for t in t.split(",")]
            stated = n in set(recs[r.pmid]["nct"]) if r.pmid in recs else False
            cls = rl.classify_link(pub, c["start_year"], types, stated)
            if cls != "reject" and (best is None or (best[0] == "suspect" and cls == "validated")):
                best = (cls, n, c, types)
        if best:
            cls, n, c, types = best
            reason = (f"CT.gov lists this paper as {'/'.join(types) or 'a stated registration number'}; paper {pub}, trial start {c['start_year']}." if cls == "validated" else
                      f"CT.gov types this paper {'/'.join(types) or 'a publication'} but the paper ({pub}) predates the trial start ({c['start_year']}): link is suspect, check before relying on it.")
            out[r.id] = dict(status=cls, nct=n, reason=reason, card=c)
        else:
            why = ("title not found in PubMed, so no registry lookup was possible" if not r.pmid else
                   f"paper from {pub}, before trial registration was routine" if pub and pub <= 2004 else
                   "no registration found that lists this paper as a result (background-only citations rejected)")
            out[r.id] = dict(status="none", reason=why)
        tally[out[r.id]["status"]] = tally.get(out[r.id]["status"], 0) + 1
    (A / "cards.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    print("records", len(out), tally)


if __name__ == "__main__":
    main()
