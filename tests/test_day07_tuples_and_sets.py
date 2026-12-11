"""Tests for Day 7: Tuples and Sets.

Run from the repository root:

    python -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from day07_tuples_and_sets import (
    Student,
    add_and_discard,
    common_items,
    count_in_tuple,
    in_either,
    in_exactly_one,
    is_subset,
    letters_in,
    min_max,
    only_in_first,
    swap,
    tuple_with_item,
    unique_items,
)


class TestTuples(unittest.TestCase):
    def test_swap(self):
        self.assertEqual(swap(1, 2), (2, 1))
        self.assertEqual(swap("a", "b"), ("b", "a"))

    def test_min_max(self):
        self.assertEqual(min_max([78, 92, 65, 92, 88]), (65, 92))
        with self.assertRaises(ValueError):
            min_max([])

    def test_tuple_with_item(self):
        original = (1, 2, 3)
        self.assertEqual(tuple_with_item(original, 4), (1, 2, 3, 4))
        self.assertEqual(original, (1, 2, 3))  # tuples never change

    def test_count_in_tuple(self):
        self.assertEqual(count_in_tuple((78, 92, 65, 92), 92), 2)
        self.assertEqual(count_in_tuple((1, 2), 99), 0)

    def test_named_tuple(self):
        student = Student(name="Mohsin", roll_no="SE-2023-001",
                          semester=7)
        self.assertEqual(student.name, "Mohsin")
        self.assertEqual(student[2], 7)  # still works like a tuple


class TestSets(unittest.TestCase):
    def test_unique_items_keeps_order(self):
        self.assertEqual(unique_items(["Ali", "Sara", "Ali", "Usman"]),
                         ["Ali", "Sara", "Usman"])
        self.assertEqual(unique_items([]), [])

    def test_common_and_only_in_first(self):
        morning = ["Ali", "Sara", "Usman"]
        evening = ["Sara", "Fatima", "Usman"]
        self.assertEqual(common_items(morning, evening), {"Sara", "Usman"})
        self.assertEqual(only_in_first(morning, evening), {"Ali"})

    def test_union_and_symmetric_difference(self):
        self.assertEqual(in_either([1, 2], [2, 3]), {1, 2, 3})
        self.assertEqual(in_exactly_one([1, 2], [2, 3]), {1, 3})

    def test_is_subset(self):
        self.assertTrue(is_subset(["Sara", "Usman"],
                                  ["Ali", "Sara", "Usman"]))
        self.assertFalse(is_subset(["Bilal"], ["Ali", "Sara"]))

    def test_add_and_discard(self):
        original = {"Ali", "Sara"}
        self.assertEqual(add_and_discard(original, "Bilal", "Ali"),
                         {"Sara", "Bilal"})
        # Discarding a missing item does not raise.
        self.assertEqual(add_and_discard(original, "Bilal", "Nobody"),
                         {"Ali", "Sara", "Bilal"})
        self.assertEqual(original, {"Ali", "Sara"})  # input not changed

    def test_letters_in(self):
        self.assertEqual(letters_in("Python"), set("python"))
        self.assertEqual(letters_in("a b a"), {"a", "b"})


if __name__ == "__main__":
    unittest.main()
