"""Tests for Day 3: Strings.

Run from the repository root:

    python -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from day03_strings import (
    contains_word,
    count_vowels,
    count_words,
    extract_username,
    format_student,
    greet,
    initials,
    is_palindrome,
    join_words,
    reverse_string,
    title_case,
)


class TestBasics(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Mohsin"), "Hello, Mohsin!")

    def test_reverse_string(self):
        self.assertEqual(reverse_string("Python"), "nohtyP")
        self.assertEqual(reverse_string(""), "")

    def test_count_vowels(self):
        self.assertEqual(count_vowels("Hello World"), 3)
        self.assertEqual(count_vowels("AEIOU"), 5)
        self.assertEqual(count_vowels("xyz"), 0)

    def test_is_palindrome(self):
        self.assertTrue(is_palindrome("madam"))
        self.assertTrue(is_palindrome("Race car"))
        self.assertFalse(is_palindrome("Python"))


class TestWords(unittest.TestCase):
    def test_count_words(self):
        self.assertEqual(count_words("Python is fun"), 3)
        self.assertEqual(count_words("  extra   spaces  "), 2)
        self.assertEqual(count_words(""), 0)

    def test_title_case(self):
        self.assertEqual(title_case("  muhammad mohsin  "), "Muhammad Mohsin")

    def test_initials(self):
        self.assertEqual(initials("Muhammad Mohsin Nehan"), "MMN")
        self.assertEqual(initials("ali"), "A")

    def test_join_words(self):
        self.assertEqual(join_words(["a", "b", "c"]), "a b c")
        self.assertEqual(join_words(["a", "b", "c"], "-"), "a-b-c")


class TestEmailAndFormatting(unittest.TestCase):
    def test_extract_username(self):
        self.assertEqual(extract_username("ali@example.com"), "ali")

    def test_extract_username_invalid(self):
        for bad in ("no-at-sign", "two@at@signs"):
            with self.assertRaises(ValueError):
                extract_username(bad)

    def test_format_student(self):
        self.assertEqual(
            format_student("Sara", 19, 87.5),
            "Sara (age 19) scored 87.5 and passed.",
        )
        self.assertIn("failed", format_student("Ali", 20, 40.0))

    def test_contains_word(self):
        self.assertTrue(contains_word("Hello World", "world"))
        self.assertFalse(contains_word("Hello World", "python"))


if __name__ == "__main__":
    unittest.main()
