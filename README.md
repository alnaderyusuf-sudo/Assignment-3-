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

The program prints the **Product ID** and **Category** of each item that needs reordering, plus a count. Rows with missing or invalid inventory values are skipped with a warning. Text such as `Out of Stock` is **not automatically converted to zero** because the supplied dataset may be inconsistent; these records require manual review.

## Validate

```bash
python -m unittest discover -s tests -v
```

## Version-control workflow

- `main`: initial import of the unmodified `inventory_data.csv` (commit message `initial data import`).
- `feature-inventory-logic`: the Python implementation, tests, and this README.
- Pull request from `feature-inventory-logic` into `main`, merged while retaining the feature branch.

## Copilot requirement

The course requires GitHub Copilot to be used as a pair programmer. To document personal Copilot usage accurately, open `inventory_checker.py` in VS Code with GitHub Copilot and ask it to review the parsing and reorder logic. Verify any suggested changes yourself and save evidence of the interaction if your instructor requests it.

Suggested Copilot request:

> Review this Python inventory CSV checker for edge cases. Explain how to report items whose stock level is below the reorder threshold and handle invalid values safely. Suggest a focused unit test.
