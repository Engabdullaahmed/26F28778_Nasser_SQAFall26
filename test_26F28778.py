import pytest
from importlib import import_module

mod = import_module("26F28778")
process_patient_queue = mod.process_patient_queue

def test_p1_empty_patients():
    res = process_patient_queue([], 2)
    assert res["admitted"] == []
    assert res["waitlist"] == []
    assert res["warnings"] == []

def test_p3_emergency_priority():
    res = process_patient_queue([{"name": "Sara", "urgency": 1}], 1)
    assert res["admitted"] == ["Sara"]
    assert res["waitlist"] == []

def test_p4_regular_admitted():
    res = process_patient_queue([{"name": "Ali", "urgency": 3}], 1)
    assert res["admitted"] == ["Ali"]
    assert res["waitlist"] == []

def test_p5_overflow_waitlist():
    res = process_patient_queue([{"name": "Omar", "urgency": 2}], 0)
    assert res["admitted"] == []
    assert res["waitlist"] == ["Omar"]

def test_tc_queue_004_mixed_queue():
    patients = [
        {"name": "Ali", "urgency": 3},
        {"name": "Sara", "urgency": 1},
        {"name": "Omar", "urgency": 2},
    ]
    res = process_patient_queue(patients, 2)
    assert res["admitted"] == ["Sara", "Ali"]
    assert res["waitlist"] == ["Omar"]

def test_iss1_emergency_capacity_warning():
    patients = [
        {"name": "Ali", "urgency": 3},
        {"name": "Sara", "urgency": 1},
    ]
    res = process_patient_queue(patients, 1)
    assert len(res["warnings"]) == 1

def test_iss2_invalid_urgency_raises_value_error():
    with pytest.raises(ValueError):
        process_patient_queue([{"name": "Test", "urgency": 5}], 2)
