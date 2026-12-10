"""Contract tests for registry linking: a CT.gov publication-list hit is NOT a link unless its citation type and dates support it."""
import pytest
from cardiotitan import registry_link as rl


def test_background_citation_is_rejected():
    # 2009 paper listed as BACKGROUND on a 2023 registration (real failure: 12 of 17 raw links on the heart sample)
    assert rl.classify_link(2009, 2023, ["BACKGROUND"], stated_in_paper=False) == "reject"


def test_result_or_derived_with_consistent_dates_is_validated():
    assert rl.classify_link(2009, 2005, ["DERIVED"], stated_in_paper=False) == "validated"
    assert rl.classify_link(2010, 2004, ["RESULT"], stated_in_paper=False) == "validated"


def test_result_but_paper_predates_trial_is_suspect_not_validated():
    assert rl.classify_link(2010, 2017, ["RESULT"], stated_in_paper=False) == "suspect"


def test_number_printed_in_paper_validates_when_dates_fit_and_not_otherwise():
    assert rl.classify_link(2012, 2010, [], stated_in_paper=True) == "validated"
    assert rl.classify_link(2009, 2023, [], stated_in_paper=True) == "reject"


def test_missing_years_fail_closed():
    assert rl.classify_link(None, 2010, ["RESULT"], stated_in_paper=False) == "suspect"
    assert rl.classify_link(2010, None, ["DERIVED"], stated_in_paper=False) == "suspect"


def test_card_from_api_json_has_the_screening_fields():
    j = {"protocolSection": {
        "identificationModule": {"nctId": "NCT00000001", "briefTitle": "B", "officialTitle": "Official"},
        "statusModule": {"overallStatus": "COMPLETED", "startDateStruct": {"date": "2005-03"}},
        "designModule": {"studyType": "INTERVENTIONAL", "designInfo": {"allocation": "RANDOMIZED", "interventionModel": "PARALLEL", "maskingInfo": {"masking": "DOUBLE"}},
                         "enrollmentInfo": {"count": 120}},
        "conditionsModule": {"conditions": ["AF"]},
        "armsInterventionsModule": {"armGroups": [{"label": "A", "type": "EXPERIMENTAL", "interventionNames": ["Drug: x"]}]},
        "outcomesModule": {"primaryOutcomes": [{"measure": "Death", "timeFrame": "1 y"}]},
        "eligibilityModule": {"eligibilityCriteria": "Inclusion: adults", "minimumAge": "18 Years"},
        "descriptionModule": {"briefSummary": "S"}}, "hasResults": True}
    c = rl.card(j)
    assert c["nct"] == "NCT00000001" and c["start_year"] == 2005 and c["allocation"] == "RANDOMIZED" and c["enrollment"] == 120
    assert c["arms"][0]["label"] == "A" and c["primary_outcomes"][0]["measure"] == "Death" and c["has_results"] is True


def test_card_rejects_payload_without_protocol_section():
    with pytest.raises(KeyError):
        rl.card({"error": "not found"})
