from src.analyzer import categorize_merchant, score_transaction


def test_categorize_merchant():
    assert categorize_merchant("Swiggy") == "Food & Dining"


def test_high_risk_transaction():
    result = score_transaction("Unknown Crypto Exchange", 120000.0, "flagged")
    assert result["risk_level"] == "HIGH"
