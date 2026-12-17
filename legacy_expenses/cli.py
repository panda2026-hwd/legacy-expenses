"""Command line interface for Legacy Expenses."""

import argparse
from pathlib import Path

from legacy_expenses.core import calculate_total


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize CSV expense records.")
    parser.add_argument("csv_file", type=Path, help="CSV file to summarize")
    args = parser.parse_args()
    with args.csv_file.open("r", encoding="utf-8", newline="") as source:
        total = calculate_total(source)
    print(f"Total: {total:.2f}")


if __name__ == "__main__":
    main()

