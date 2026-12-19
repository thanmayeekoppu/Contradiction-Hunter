from modules.fact_extractor import extract_facts
from modules.contradiction_engine import compare_statements

def test_explicit_times_flagged():
    facts = {
        "A": extract_facts("I arrived at 9:15 PM."),
        "B": extract_facts("I arrived at 10:40 PM.")
    }
    assert len(compare_statements(facts)) == 1

def test_approximate_time_not_auto_flagged():
    facts = {
        "A": extract_facts("I arrived around 9 PM."),
        "B": extract_facts("I arrived at 9:15 PM.")
    }
    assert len(compare_statements(facts)) == 0
