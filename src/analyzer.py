import csv
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

load_dotenv()


def categorize_merchant(merchant: str) -> str:
    name = merchant.lower()
    if "swiggy" in name or "cafe" in name:
        return "Food & Dining"
    if "aws" in name or "cloud" in name:
        return "Cloud & Software"
    return "General"


def score_transaction(merchant: str, amount: float, status: str = "completed") -> dict:
    name = merchant.lower()
    category = categorize_merchant(merchant)
    score = 10

    if status.lower() == "credit":
        return {"category": "Income & Credits", "risk_score": 0, "risk_level": "LOW"}
    if amount >= 100000:
        score += 45
    elif amount >= 50000:
        score += 30
    if "unknown" in name or "crypto" in name:
        score += 35
    if status.lower() == "flagged":
        score += 15

    score = min(score, 100)
    level = "HIGH" if score >= 70 else ("MEDIUM" if score >= 35 else "LOW")
    return {"category": category, "risk_score": score, "risk_level": level}


def summarize_spend(summary_text: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "Missing GEMINI_API_KEY in .env"
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"Give 2 short financial tips for: {summary_text}",
    )
    return (response.text or "").strip()


def load_and_score_csv(csv_path: str | Path) -> list[dict]:
    path = Path(csv_path)
    results: list[dict] = []

    with path.open(mode="r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            merchant = (row.get("merchant") or "").strip()
            amount = float((row.get("amount") or "0").strip())
            status = (row.get("status") or "completed").strip()

            scored = score_transaction(merchant=merchant, amount=amount, status=status)
            results.append(
                {
                    "merchant": merchant,
                    "amount": amount,
                    "status": status,
                    "category": scored["category"],
                    "risk_score": scored["risk_score"],
                    "risk_level": scored["risk_level"],
                }
            )

    return results
