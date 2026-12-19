"""Standard-library unit tests for the inventory checker."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from inventory_checker import find_items_to_reorder, parse_count


class InventoryCheckerTests(unittest.TestCase):
    def test_whole_number_counts(self):
        for text, expected in [("5", 5), ("  12 ", 12), ("0", 0), ("12.0", 12), ("1,000", 1000)]:
            with self.subTest(text=text):
                self.assertEqual(parse_count(text), expected)

    def test_invalid_counts(self):
        for text in ["", " ", None, "Out of Stock", "unknown", "1,2", "2.5", "-3", "NaN"]:
            with self.subTest(text=text):
                self.assertIsNone(parse_count(text))

    def test_below_threshold_only_and_invalid_row_skipped(self):
        sample = (
            "product_id,category,stock_level,reorder_threshold,unit_price\n"
            "P1,Home,4,5,1.00\n"
            "P2,Home,5,5,1.00\n"
            "P3,Apparel,8,5,1.00\n"
            "P4,Electronics,Out of Stock,3,1.00\n"
            "P5,Home,0,1,1.00\n"
            "P6,Home,,1,1.00\n"
        )
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "inventory.csv"
            path.write_text(sample, encoding="utf-8")
            warnings = io.StringIO()
            with contextlib.redirect_stderr(warnings):
                result = find_items_to_reorder(path)
        self.assertEqual(result, [("P1", "Home"), ("P4", "Electronics"), ("P5", "Home")])
        self.assertIn("line 7, product P6", warnings.getvalue())

    def test_missing_required_header(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "inventory.csv"
            path.write_text("product_id,category,stock_level\nP1,Home,1\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "reorder_threshold"):
                find_items_to_reorder(path)

    def test_real_dataset_reorder_results(self):
        file_path = Path(__file__).resolve().parents[1] / "inventory_data.csv"
        warnings = io.StringIO()
        with contextlib.redirect_stderr(warnings):
            result = find_items_to_reorder(file_path)
        self.assertEqual(
            [product_id for product_id, _ in result],
            ["P1001", "P1002", "P1003", "P1005", "P1006", "P1007", "P1010"],
        )
        self.assertEqual(warnings.getvalue().count("Warning:"), 1)
        self.assertIn("P1009", warnings.getvalue())


if __name__ == "__main__":
    unittest.main()
