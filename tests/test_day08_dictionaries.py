"""Tests for Day 8: Dictionaries.

Run from the repository root:

    python -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from day08_dictionaries import (
    get_or_default,
    group_by_first_letter,
    invert,
    keys_sorted_by_value,
    merge,
    nested_lookup,
    remove_key,
    set_value,
    top_key,
    total_values,
    word_counts,
)


class TestBasics(unittest.TestCase):
    def test_get_or_default(self):
        marks = {"Maths": 92}
        self.assertEqual(get_or_default(marks, "Maths"), 92)
        self.assertIsNone(get_or_default(marks, "Chemistry"))
        self.assertEqual(get_or_default(marks, "Chemistry", 0), 0)

    def test_set_and_remove_do_not_mutate(self):
        original = {"Maths": 92, "Physics": 85}
        self.assertEqual(set_value(original, "Urdu", 95),
                         {"Maths": 92, "Physics": 85, "Urdu": 95})
        self.assertEqual(remove_key(original, "Physics"), {"Maths": 92})
        # Removing a missing key is fine, not an error.
        self.assertEqual(remove_key(original, "Chemistry"), original)
        self.assertEqual(original, {"Maths": 92, "Physics": 85})

    def test_merge_second_wins(self):
        self.assertEqual(merge({"a": 1, "b": 2}, {"b": 3, "c": 4}),
                         {"a": 1, "b": 3, "c": 4})


class TestPatterns(unittest.TestCase):
    def test_word_counts(self):
        self.assertEqual(
            word_counts("python is fun and python is easy"),
            {"python": 2, "is": 2, "fun": 1, "and": 1, "easy": 1})
        self.assertEqual(word_counts(""), {})

    def test_group_by_first_letter(self):
        self.assertEqual(
            group_by_first_letter(["apple", "banana", "avocado", "berry"]),
            {"a": ["apple", "avocado"], "b": ["banana", "berry"]})

    def test_invert(self):
        self.assertEqual(invert({"a": 1, "b": 2}), {1: "a", 2: "b"})

    def test_top_key_and_total(self):
        marks = {"Maths": 92, "Physics": 85, "English": 88}
        self.assertEqual(top_key(marks), "Maths")
        self.assertEqual(total_values(marks), 265)
        with self.assertRaises(ValueError):
            top_key({})

    def test_keys_sorted_by_value(self):
        marks = {"Maths": 92, "Physics": 85, "English": 88}
        self.assertEqual(keys_sorted_by_value(marks),
                         ["Maths", "English", "Physics"])


class TestNested(unittest.TestCase):
    def test_nested_lookup(self):
        student = {"name": "Mohsin",
                   "address": {"city": "Bahawalpur"}}
        self.assertEqual(nested_lookup(student, "address", "city"),
                         "Bahawalpur")
        self.assertIsNone(nested_lookup(student, "address", "zip"))
        self.assertIsNone(nested_lookup(student, "phone", "number"))


if __name__ == "__main__":
    unittest.main()
