"""List warehouse products below their reorder thresholds."""

import csv
import sys
from pathlib import Path
from decimal import Decimal, InvalidOperation


def parse_count(value):
    """Return a non-negative whole number, or None if the value is invalid."""
    if value is None:
        return None
    text = value.strip()
    if "," in text:
        groups = text.split(",")
        if not (1 <= len(groups[0]) <= 3 and groups[0].isdigit()):
            return None
        if any(len(group) != 3 or not group.isdigit() for group in groups[1:]):
            return None
        text = "".join(groups)
    try:
        count = Decimal(text)
    except InvalidOperation:
        return None
    if not count.is_finite() or count < 0 or count != count.to_integral_value():
        return None
    return int(count)


def find_items_to_reorder(csv_path):
    required = {"product_id", "category", "stock_level", "reorder_threshold"}
    items = []

    with open(csv_path, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError("Missing CSV columns: " + ", ".join(sorted(missing)))

        for row in reader:
            product_id = (row.get("product_id") or "").strip()
            category = (row.get("category") or "").strip()
            stock_text = (row.get("stock_level") or "").strip()
            # An explicit stockout means zero. A blank count is unknown.
            stock = 0 if stock_text.casefold() == "out of stock" else parse_count(stock_text)
            threshold = parse_count(row.get("reorder_threshold"))

            if not product_id or not category or stock is None or threshold is None:
                print(
                    f"Warning: line {reader.line_num}, product {product_id or '?'} "
                    "skipped (missing or invalid data).",
                    file=sys.stderr,
                )
                continue
            if stock < threshold:
                items.append((product_id, category))

    return items


def main():
    if len(sys.argv) > 2:
        print(f"Usage: {Path(sys.argv[0]).name} [csv_path]", file=sys.stderr)
        return 2

    csv_path = (
        Path(sys.argv[1])
        if len(sys.argv) == 2
        else Path(__file__).resolve().with_name("inventory_data.csv")
    )

    try:
        items = find_items_to_reorder(csv_path)
    except (OSError, csv.Error, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print("INVENTORY REORDER REPORT")
    print("------------------------")
    for product_id, category in items:
        print(f"Product ID: {product_id} | Category: {category}")
    print(f"Total products to reorder: {len(items)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
