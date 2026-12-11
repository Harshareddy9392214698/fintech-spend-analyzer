from src import analyzer
from src.analyzer import categorize_merchant, score_transaction


def test_categorize_merchant():
    assert categorize_merchant("Swiggy") == "Food & Dining"


def test_high_risk_transaction():
    result = score_transaction("Unknown Crypto Exchange", 120000.0, "flagged")
    assert result["risk_level"] == "HIGH"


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


def test_load_and_score_csv(tmp_path):
    csv_file = tmp_path / "transactions.csv"
    csv_file.write_text(
        "merchant,amount,status\n"
        "Swiggy,1200,completed\n"
        "Crypto Vault,85000,flagged\n",
        encoding="utf-8",
    )

    rows = analyzer.load_and_score_csv(csv_file)
    assert len(rows) == 2
    assert rows[0]["category"] == "Food & Dining"
    assert rows[0]["risk_level"] == "LOW"
    assert rows[1]["risk_level"] == "HIGH"
    assert rows[1]["risk_score"] == 90


def test_export_scored_csv(tmp_path):
    rows = [
        {
            "merchant": "Swiggy",
            "amount": 1200.0,
            "status": "completed",
            "category": "Food & Dining",
            "risk_score": 10,
            "risk_level": "LOW",
        },
        {
            "merchant": "Unknown Crypto Exchange",
            "amount": 120000.0,
            "status": "flagged",
            "category": "General",
            "risk_score": 100,
            "risk_level": "HIGH",
        },
    ]
    out_file = tmp_path / "scored.csv"

    saved = analyzer.export_scored_csv(rows, out_file)
    assert saved.exists()
    content = saved.read_text(encoding="utf-8")
    assert "merchant,amount,status,category,risk_score,risk_level" in content
    assert "Unknown Crypto Exchange,120000.0,flagged,General,100,HIGH" in content
