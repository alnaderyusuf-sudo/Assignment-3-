"""Print inventory products whose stock is below their reorder threshold.

Run: python inventory_checker.py [optional/path/to/inventory_data.csv]
No third-party packages are required.
"""

import csv
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

REQUIRED_COLUMNS = {"product_id", "category", "stock_level", "reorder_threshold"}


def parse_count(value):
    """Convert whole-number inventory counts; reject missing or inconsistent data."""
    if value is None:
        return None

    text = value.strip().replace(",", "")
    if not text:
        return None

    try:
        count = Decimal(text)
    except InvalidOperation:
        return None

    if not count.is_finite() or count < 0 or count != count.to_integral_value():
        return None
    return int(count)


def find_items_to_reorder(csv_path):
    """Return (product_id, category) pairs for products below the threshold."""
    results = []

    with open(csv_path, encoding="utf-8-sig", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        missing = REQUIRED_COLUMNS - set(reader.fieldnames or [])
        if missing:
            raise ValueError("Missing CSV columns: " + ", ".join(sorted(missing)))

        for line_number, row in enumerate(reader, start=2):
            product_id = (row.get("product_id") or "").strip()
            category = (row.get("category") or "").strip()
            stock = parse_count(row.get("stock_level"))
            threshold = parse_count(row.get("reorder_threshold"))

            if not product_id or not category or stock is None or threshold is None:
                print(
                    f"Warning: skipping line {line_number} due to missing or invalid data.",
                    file=sys.stderr,
                )
                continue

            if stock < threshold:
                results.append((product_id, category))

    return results


def main():
    csv_path = (
        Path(sys.argv[1]) if len(sys.argv) > 1
        else Path(__file__).with_name("inventory_data.csv")
    )

    try:
        items = find_items_to_reorder(csv_path)
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print("INVENTORY REORDER REPORT")
    print("------------------------")
    if not items:
        print("No products need reordering.")
    for product_id, category in items:
        print(f"Product ID: {product_id} | Category: {category}")
    print(f"Total products to reorder: {len(items)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
