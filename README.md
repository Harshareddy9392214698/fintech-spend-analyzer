# FinTech Spend Analyzer

Python transaction analysis tool with rule-based merchant categorization, transaction risk scoring, and AI-powered spend insights using Google Gemini (`gemini-3.5-flash-lite`).

## Features
- **Merchant Categorization (`categorize_merchant`):** Classifies merchants into `Food & Dining`, `Cloud & Software`, or `General`.
- **Risk Scoring (`score_transaction`):** Evaluates status (`credit`, `flagged`, `completed`), amount thresholds (`50,000` and `100,000`), and high-risk keywords (`unknown`, `crypto`) to assign a `0-100` risk score and `LOW` / `MEDIUM` / `HIGH` risk level.
- **AI Spend Insights (`summarize_spend`):** Loads `GEMINI_API_KEY` from `.env` and calls `gemini-3.5-flash-lite` via `google-genai` to generate two actionable financial tips.

## Setup
1. Install dependencies:
   ```cmd
   pip install google-genai python-dotenv pytest anyio

