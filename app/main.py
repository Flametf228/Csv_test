import argparse
import sys
from app.reader import read_csv_files
from app.reports import SUPPORTED_REPORTS
from tabulate import tabulate

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--files", nargs="+", required=True, help="input csv files")
    parser.add_argument("--report", required=True, help="Report name (e.g., average-rating)")

    args = parser.parse_args()

    if args.report not in SUPPORTED_REPORTS:
        print(f"Unknown report: '{args.report}'. Supported: {list(SUPPORTED_REPORTS.keys())}", file=sys.stderr)
        sys.exit(1)

    try:
        records = read_csv_files(args.files)
        report_func = SUPPORTED_REPORTS[args.report]
        report_data = report_func(records)
        print(tabulate(report_data, headers="keys", tablefmt="grid"))

    except FileNotFoundError as e:
        print(e, file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
