"""Tests for Day 6: Lists.

Run from the repository root:

    python -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from day06_lists import (
    add_and_remove,
    chunk,
    count_occurrences,
    filter_evens,
    find_all_positions,
    flatten,
    get_or_default,
    insert_sorted,
    merge_sorted,
    remove_duplicates,
    rotate,
    safe_copy_demo,
    second_largest,
    sorted_by_length,
)


class TestAccess(unittest.TestCase):
    def test_get_or_default(self):
        numbers = [10, 20, 30]
        self.assertEqual(get_or_default(numbers, 0), 10)
        self.assertEqual(get_or_default(numbers, -1), 30)
        self.assertEqual(get_or_default(numbers, 10), 0)
        self.assertEqual(get_or_default(numbers, 10, -1), -1)
        self.assertEqual(get_or_default([], 0, 99), 99)


class TestChangingLists(unittest.TestCase):
    def test_add_and_remove(self):
        original = [1, 2, 3]
        self.assertEqual(add_and_remove(original, 4, 2), [1, 3, 4])
        # Missing value to remove: only the append happens.
        self.assertEqual(add_and_remove(original, 4, 99), [1, 2, 3, 4])
        self.assertEqual(original, [1, 2, 3])  # input not changed

    def test_insert_sorted(self):
        original = [10, 20, 30]
        self.assertEqual(insert_sorted(original, 25), [10, 20, 25, 30])
        self.assertEqual(insert_sorted(original, 5), [5, 10, 20, 30])
        self.assertEqual(original, [10, 20, 30])

    def test_remove_duplicates(self):
        self.assertEqual(remove_duplicates([1, 2, 2, 3, 1, 4]), [1, 2, 3, 4])
        self.assertEqual(remove_duplicates([]), [])


class TestSearchingAndStats(unittest.TestCase):
    def test_second_largest(self):
        self.assertEqual(second_largest([88, 72, 95, 72, 61]), 88)
        for bad in ([5, 5], [7], []):
            with self.assertRaises(ValueError):
                second_largest(bad)

    def test_count_and_positions(self):
        scores = [88, 72, 95, 72, 61]
        self.assertEqual(count_occurrences(scores, 72), 2)
        self.assertEqual(count_occurrences(scores, 100), 0)
        self.assertEqual(find_all_positions(scores, 72), [1, 3])
        self.assertEqual(find_all_positions(scores, 100), [])


class TestTransforms(unittest.TestCase):
    def test_flatten(self):
        self.assertEqual(flatten([[1, 2], [3], [4, 5]]), [1, 2, 3, 4, 5])
        self.assertEqual(flatten([]), [])
        self.assertEqual(flatten([[], []]), [])

    def test_chunk(self):
        self.assertEqual(chunk([1, 2, 3, 4, 5, 6, 7], 3),
                         [[1, 2, 3], [4, 5, 6], [7]])
        self.assertEqual(chunk([], 3), [])
        with self.assertRaises(ValueError):
            chunk([1, 2], 0)

    def test_rotate(self):
        numbers = [1, 2, 3, 4, 5]
        self.assertEqual(rotate(numbers, 2), [4, 5, 1, 2, 3])
        self.assertEqual(rotate(numbers, 0), numbers)
        self.assertEqual(rotate(numbers, 5), numbers)
        self.assertEqual(rotate(numbers, 7), [4, 5, 1, 2, 3])
        self.assertEqual(rotate([], 3), [])
        self.assertEqual(numbers, [1, 2, 3, 4, 5])  # input not changed

    def test_merge_sorted(self):
        self.assertEqual(merge_sorted([1, 3, 5], [2, 4, 6]),
                         [1, 2, 3, 4, 5, 6])
        self.assertEqual(merge_sorted([], [1]), [1])
        self.assertEqual(merge_sorted([1], []), [1])

    def test_filter_evens(self):
        self.assertEqual(filter_evens([1, 2, 3, 4, 5, 6]), [2, 4, 6])

    def test_sorted_by_length(self):
        self.assertEqual(sorted_by_length(["banana", "fig", "apple", "kiwi"]),
                         ["fig", "kiwi", "apple", "banana"])


class TestCopying(unittest.TestCase):
    def test_safe_copy_demo(self):
        original, copied = safe_copy_demo()
        self.assertEqual(original, [1, 2, 3])
        self.assertEqual(copied, [1, 2, 3, 4])


if __name__ == "__main__":
    unittest.main()
