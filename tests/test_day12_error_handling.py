"""Tests for Day 12: Error Handling (try/except).

Run from the repository root:

    python -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from day12_error_handling import (
    InvalidAgeError,
    average,
    convert_all,
    describe_age,
    divide_with_report,
    first_number,
    get_item,
    get_value,
    parse_float,
    parse_int,
    percentage,
    safe_average,
    safe_divide,
    safe_percentage,
    validate_age,
)


class TestSafeDivide(unittest.TestCase):
    def test_normal_division(self):
        self.assertEqual(safe_divide(10, 2), 5.0)
        self.assertEqual(safe_divide(7, 2), 3.5)

    def test_divide_by_zero_returns_none(self):
        self.assertIsNone(safe_divide(10, 0))


class TestParsing(unittest.TestCase):
    def test_parse_int_valid(self):
        self.assertEqual(parse_int("42"), 42)
        self.assertEqual(parse_int("  -7 "), -7)

    def test_parse_int_invalid_uses_default(self):
        self.assertEqual(parse_int("abc"), 0)
        self.assertEqual(parse_int("3.14"), 0)
        self.assertEqual(parse_int("abc", default=-1), -1)
        self.assertEqual(parse_int(None), 0)

    def test_parse_float(self):
        self.assertEqual(parse_float("3.14"), 3.14)
        self.assertEqual(parse_float("nope"), 0.0)
        self.assertEqual(parse_float("nope", default=1.5), 1.5)


class TestSafeAccess(unittest.TestCase):
    def test_get_item(self):
        self.assertEqual(get_item([10, 20, 30], 1), 20)
        self.assertEqual(get_item([10, 20], 5, default="missing"), "missing")
        self.assertIsNone(get_item([], 0))

    def test_get_value(self):
        self.assertEqual(get_value({"a": 1}, "a"), 1)
        self.assertEqual(get_value({"a": 1}, "b", default=0), 0)
        self.assertIsNone(get_value({}, "x"))


class TestRaising(unittest.TestCase):
    def test_average(self):
        self.assertEqual(average([10, 20, 30]), 20.0)

    def test_average_empty_raises(self):
        with self.assertRaises(ValueError):
            average([])

    def test_safe_average(self):
        self.assertEqual(safe_average([10, 20]), 15.0)
        self.assertEqual(safe_average([]), 0.0)

    def test_percentage(self):
        self.assertEqual(percentage(25, 100), 25.0)
        with self.assertRaises(ZeroDivisionError):
            percentage(25, 0)
        self.assertEqual(safe_percentage(25, 0), 0.0)


class TestCustomException(unittest.TestCase):
    def test_validate_age_valid(self):
        self.assertEqual(validate_age(0), 0)
        self.assertEqual(validate_age(25), 25)
        self.assertEqual(validate_age(150), 150)

    def test_validate_age_invalid(self):
        with self.assertRaises(InvalidAgeError):
            validate_age(-1)
        with self.assertRaises(InvalidAgeError):
            validate_age(151)
        with self.assertRaises(InvalidAgeError):
            validate_age("25")
        # Custom error is also a ValueError, so broad handlers catch it.
        with self.assertRaises(ValueError):
            validate_age(-5)

    def test_describe_age(self):
        self.assertEqual(describe_age(8), "child")
        self.assertEqual(describe_age(16), "teenager")
        self.assertEqual(describe_age(25), "adult")
        self.assertEqual(describe_age(70), "senior")
        self.assertTrue(describe_age(-5).startswith("Invalid age:"))


class TestElseFinallyAndLoops(unittest.TestCase):
    def test_divide_with_report(self):
        self.assertIn("= 5.0", divide_with_report(10, 2))
        self.assertIn("cannot divide by zero", divide_with_report(10, 0))

    def test_convert_all_skips_invalid(self):
        self.assertEqual(convert_all(["1", "x", "3", " 4 "]), [1, 3, 4])
        self.assertEqual(convert_all(["a", "b"]), [])
        self.assertEqual(convert_all([]), [])

    def test_first_number(self):
        self.assertEqual(first_number(["x", "7", "9"]), 7)
        self.assertIsNone(first_number(["x", "y"]))
        self.assertIsNone(first_number([]))


if __name__ == "__main__":
    unittest.main()
