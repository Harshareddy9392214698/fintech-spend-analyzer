from src.analyzer import categorize_merchant, score_transaction


def test_categorize_merchant():
    assert categorize_merchant("Swiggy") == "Food & Dining"


def test_high_risk_transaction():
    result = score_transaction("Unknown Crypto Exchange", 120000.0, "flagged")
    assert result["risk_level"] == "HIGH"
from src import analyzer


def test_summarize_spend_missing_key(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.setattr(analyzer, "load_dotenv", lambda: None)
    result = analyzer.summarize_spend("Spent 1200 on Swiggy")
    assert "GEMINI_API_KEY" in result


def test_summarize_spend_mocked(monkeypatch):
    monkeypatch.setenv("GEMINI_API_KEY", "test-key")

    class FakeResponse:
        text = "1. Track recurring spend.\n2. Set a weekly cap."

    class FakeModels:
        def generate_content(self, model, contents):
            return FakeResponse()

    class FakeClient:
        def __init__(self, api_key):
            self.models = FakeModels()

    monkeypatch.setattr(analyzer.genai, "Client", FakeClient)
    result = analyzer.summarize_spend("Spent 5000 on AWS")
    assert "Track recurring spend" in result
