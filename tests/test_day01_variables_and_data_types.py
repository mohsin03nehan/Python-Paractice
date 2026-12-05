"""Tests for Day 1: Variables and Data Types.

Run from the repository root:

    python -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from day01_variables_and_data_types import (
    describe,
    is_whole_number,
    student_summary,
    swap,
    to_int,
    type_name,
    unique_items,
)


class TestTypeName(unittest.TestCase):
    def test_common_types(self):
        self.assertEqual(type_name(42), "int")
        self.assertEqual(type_name(3.14), "float")
        self.assertEqual(type_name("hello"), "str")
        self.assertEqual(type_name(True), "bool")
        self.assertEqual(type_name([1, 2]), "list")
        self.assertEqual(type_name((1, 2)), "tuple")
        self.assertEqual(type_name({"a": 1}), "dict")

    def test_describe(self):
        self.assertEqual(describe(42), "42 is of type int")


class TestIsWholeNumber(unittest.TestCase):
    def test_integers(self):
        self.assertTrue(is_whole_number(0))
        self.assertTrue(is_whole_number(-5))

    def test_non_integers(self):
        self.assertFalse(is_whole_number(3.0))
        self.assertFalse(is_whole_number("42"))
        # bool is a subclass of int, but must not count as a number here.
        self.assertFalse(is_whole_number(True))


class TestToInt(unittest.TestCase):
    def test_valid_strings(self):
        self.assertEqual(to_int("42"), 42)
        self.assertEqual(to_int("  -7  "), -7)

    def test_invalid_string_raises(self):
        with self.assertRaises(ValueError):
            to_int("forty-two")


class TestSwapAndUnique(unittest.TestCase):
    def test_swap(self):
        self.assertEqual(swap(1, 2), (2, 1))
        self.assertEqual(swap("a", "b"), ("b", "a"))

    def test_unique_items_keeps_order(self):
        self.assertEqual(unique_items([3, 1, 3, 2, 1]), [3, 1, 2])
        self.assertEqual(unique_items([]), [])


class TestStudentSummary(unittest.TestCase):
    def test_passing_student(self):
        result = student_summary("Ali", 20, 75.0)
        self.assertEqual(result["name"], "Ali")
        self.assertTrue(result["passed"])

    def test_failing_student(self):
        self.assertFalse(student_summary("Sara", 19, 40.0)["passed"])

    def test_negative_age_raises(self):
        with self.assertRaises(ValueError):
            student_summary("Ali", -1, 75.0)


if __name__ == "__main__":
    unittest.main()
