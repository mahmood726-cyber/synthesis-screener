import pytest

from cardiotitan.known_trials import linked_trials

# Made-up acronyms and numbers: the test is of the matching rule only.
KNOWN = {"ALPHA": "NCT00000001", "BETA-6": "NCT00000002", "GAMMA": None}


def test_title_acronym_and_registration_number_link():
    assert linked_trials({"title": "Kidney outcomes in the ALPHA trial"}, KNOWN) == ["ALPHA"]
    assert linked_trials({"title": "A post hoc analysis", "abstract": "Registered NCT00000002."}, KNOWN) == ["BETA-6"]
    assert linked_trials({"title": "Pooled ALPHA and GAMMA results"}, KNOWN) == ["ALPHA", "GAMMA"]


def test_look_alikes_do_not_link():
    assert linked_trials({"title": "The alpha subunit"}, KNOWN) == []
    assert linked_trials({"title": "ALPHA-2 agonists"}, KNOWN) == []
    assert linked_trials({"title": "ALPHABET study"}, KNOWN) == []
    assert linked_trials({"title": "A new trial", "abstract": "Unlike ALPHA, we found"}, KNOWN) == []


def test_an_unknown_registration_number_blocks_linking():
    assert linked_trials({"title": "New drug compared with ALPHA", "abstract": "NCT09999999"}, KNOWN) == []
    assert linked_trials({"title": "ALPHA", "abstract": "NCT00000001 and NCT09999999"}, KNOWN) == []


def test_no_known_trials_fails():
    with pytest.raises(ValueError):
        linked_trials({"title": "x"}, {})
