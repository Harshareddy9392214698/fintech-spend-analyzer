# FinTech Spend & Risk Analyzer

Python CLI and rule-based transaction risk scoring engine with batch CSV processing, CSV export, and Google Gemini (`gemini-3.5-flash-lite`) financial spend summaries.

## Features
- **Merchant Categorization & Risk Scoring (`src/analyzer.py`):** Classifies transactions (`Food & Dining`, `Cloud & Software`, `Income & Credits`, `General`) and assigns `LOW`, `MEDIUM`, or `HIGH` risk scores (`0-100`).
- **Batch CSV Load & Export:** Reads transaction CSVs (`merchant,amount,status`) via `load_and_score_csv` and exports scored results via `export_scored_csv`.
- **Gemini Spend Summarizer:** Generates concise financial tips via `summarize_spend` using `GEMINI_API_KEY`.
- **CLI & Unit Tests:** Supports `--csv`, `--out`, `--summary`, and `--summarize-csv` in `main.py`, tested with `pytest`.

## Setup
```bash
pip install -r requirements.txt
```
Create `.env` in the project root:
```env
GEMINI_API_KEY=your_api_key_here
```

## Usage
```bash
python main.py --csv transactions.csv --out scored_out.csv --summarize-csv
python -m pytest -v
```
