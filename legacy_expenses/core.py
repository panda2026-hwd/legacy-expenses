"""Core CSV parsing and expense totaling."""

import csv
from decimal import Decimal
from typing import TextIO


def calculate_total(source: TextIO) -> Decimal:
    """Return the net total from a CSV file with description, amount, type columns."""
    total = Decimal("0.00")
    for row in csv.DictReader(source):
        amount = Decimal(row["amount"])
        if row["type"] == "expense":
            total += amount
        elif row["type"] == "refund":
            total += amount  # Exercise defect: refunds should reduce the total.
        else:
            raise ValueError(f"Unsupported transaction type: {row['type']}")
    return total

