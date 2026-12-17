# Legacy Expenses

Legacy Expenses is a small Python 3.11 command-line exercise for summarizing CSV reimbursement records. CSV files use the columns `description,amount,type`; each type is `expense` or `refund`. Expenses increase the total, and refunds reduce it.

Run the sample from the project root:

```bash
python -m legacy_expenses.cli samples/mixed.csv
```

Run the test suite:

```bash
python -m unittest discover -s tests -v
```

