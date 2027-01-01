import json
from pathlib import Path


def load_cases():
    # Find the dataset file inside tests/fixtures.
    dataset_path = Path(__file__).parent / "fixtures" / "offercheck_cases.json"

    # Read the JSON file and convert it into a Python list.
    with dataset_path.open("r", encoding="utf-8") as file:
        cases = json.load(file)

    return cases


def test_offercheck_cases_have_required_fields():
    cases = load_cases()

    required_fields = [
        "id",
        "source",
        "claimed_company",
        "sender_email",
        "message",
        "expected_verdict",
        "expected_confidence",
        "expected_reason_codes",
        "notes",
    ]

    allowed_verdicts = ["low_risk", "needs_verification", "high_risk"]
    allowed_confidence = ["low", "medium", "high"]

    seen_ids = []

    for case in cases:
        # Every case must contain every required field.
        for field in required_fields:
            assert field in case

        # Case IDs must not repeat.
        assert case["id"] not in seen_ids
        seen_ids.append(case["id"])

        # Verdict and confidence must use our fixed names.
        assert case["expected_verdict"] in allowed_verdicts
        assert case["expected_confidence"] in allowed_confidence

        # Every case must explain at least one expected reason.
        assert len(case["expected_reason_codes"]) > 0


def test_offercheck_cases_are_balanced():
    cases = load_cases()

    low_risk_count = 0
    needs_verification_count = 0
    high_risk_count = 0

    for case in cases:
        if case["expected_verdict"] == "low_risk":
            low_risk_count = low_risk_count + 1
        elif case["expected_verdict"] == "needs_verification":
            needs_verification_count = needs_verification_count + 1
        elif case["expected_verdict"] == "high_risk":
            high_risk_count = high_risk_count + 1

    assert low_risk_count == 3
    assert needs_verification_count == 3
    assert high_risk_count == 3