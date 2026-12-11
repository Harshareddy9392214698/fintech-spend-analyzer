import argparse
from src.analyzer import load_and_score_csv, summarize_spend


def main() -> None:
    parser = argparse.ArgumentParser(description="FinTech Spend Analyzer CLI")
    parser.add_argument("--csv", dest="csv_path", help="Path to transactions CSV file")
    parser.add_argument("--summary", dest="summary_prompt", help="Text prompt for Gemini spend summary")
    parser.add_argument(
        "--summarize-csv",
        action="store_true",
        help="Generate Gemini spend tips from the scored CSV rows",
    )
    args = parser.parse_args()

    rows = []
    if args.csv_path:
        rows = load_and_score_csv(args.csv_path)
        for item in rows:
            print(
                f"{item['merchant']} | {item['category']} | "
                f"{item['amount']} | {item['risk_level']} ({item['risk_score']})"
            )

    if args.summarize_csv and rows:
        print("\n" + summarize_spend(str(rows)))
    elif args.summary_prompt:
        print(summarize_spend(args.summary_prompt))


if __name__ == "__main__":
    main()

