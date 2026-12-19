# Inventory Reorder Checker

A Python utility for identifying warehouse products whose `stock_level` is below the `reorder_threshold`.

## Run

Python 3 is required. No additional packages are needed.

```bash
python inventory_checker.py
```

You may also provide a different CSV file:

```bash
python inventory_checker.py path/to/inventory_data.csv
```

The report lists the product ID and category when stock is strictly below the reorder threshold. A count equal to the threshold does not trigger a warning.

In the supplied CSV, P1007 is marked `Out of Stock`, which means zero units against a threshold of 10. P1009 has a blank count, so the checker flags it for review and skips the comparison. Seven products need reordering.

## Run the tests

```bash
python -m unittest discover -s tests -v
```

GitHub Copilot generated a revised Python script for handling stockouts and missing counts. The final version includes additional input checks and tests against the supplied CSV.
