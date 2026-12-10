"""Link a PubMed record to a ClinicalTrials.gov registration and build a screening card from the full registry record.

A record in a registration's publication list is NOT automatically that trial's report: registrants also list background citations.
On the Cochrane heart sample 12 of 17 raw links were background citations or date-impossible. So a link is accepted only when
  - CT.gov types the citation RESULT or DERIVED (or the registration number is printed in the paper itself), AND
  - the paper is not older than the trial's start (one year of slack).
Anything typed RESULT/DERIVED but with impossible dates is 'suspect' (shown with a warning, never used to exclude). Everything else is 'reject'.
Missing years fail closed to 'suspect'. Network access (CT.gov API v2) is left to callers; this module only interprets payloads."""
from __future__ import annotations

GOOD_TYPES = {"RESULT", "DERIVED"}


def date_plausible(pub_year, start_year, slack: int = 1):
    """True/False, or None when either year is unknown."""
    if pub_year is None or start_year is None:
        return None
    return pub_year >= start_year - slack


def classify_link(pub_year, start_year, ref_types, stated_in_paper: bool) -> str:
    """'validated' | 'suspect' | 'reject' (see module docstring)."""
    ok = date_plausible(pub_year, start_year)
    typed = bool(GOOD_TYPES & set(ref_types or []))
    if not (typed or stated_in_paper):
        return "reject"
    if ok is None:
        return "suspect"
    if ok:
        return "validated"
    return "suspect" if typed else "reject"


def _year(s):
    s = str(s or "")
    return int(s[:4]) if s[:4].isdigit() else None


def card(j: dict) -> dict:
    """Screening card from a CT.gov API v2 study payload. Raises KeyError on an error payload."""
    p = j["protocolSection"]
    ident, status, design = p["identificationModule"], p.get("statusModule", {}), p.get("designModule", {})
    info = design.get("designInfo", {})
    arms = [dict(label=a.get("label", ""), type=a.get("type", ""), interventions=a.get("interventionNames", []), description=a.get("description", ""))
            for a in p.get("armsInterventionsModule", {}).get("armGroups", [])]
    elig = p.get("eligibilityModule", {})
    return dict(nct=ident["nctId"], title=ident.get("briefTitle", ""), official_title=ident.get("officialTitle", ""),
                status=status.get("overallStatus", ""), start_year=_year(status.get("startDateStruct", {}).get("date")),
                study_type=design.get("studyType", ""), allocation=info.get("allocation", ""), model=info.get("interventionModel", ""),
                masking=info.get("maskingInfo", {}).get("masking", ""), enrollment=design.get("enrollmentInfo", {}).get("count"),
                conditions=p.get("conditionsModule", {}).get("conditions", []), summary=p.get("descriptionModule", {}).get("briefSummary", ""),
                arms=arms, primary_outcomes=[dict(measure=o.get("measure", ""), time_frame=o.get("timeFrame", "")) for o in p.get("outcomesModule", {}).get("primaryOutcomes", [])],
                eligibility=elig.get("eligibilityCriteria", ""), min_age=elig.get("minimumAge", ""), max_age=elig.get("maximumAge", ""), sex=elig.get("sex", ""),
                has_results=bool(j.get("hasResults")))
