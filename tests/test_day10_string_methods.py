"""Tests for Day 10: String Methods.

Run from the repository root:

    python -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from day10_string_methods import (
    align_text,
    case_variants,
    classify_text,
    clean_text,
    count_occurrences,
    find_word,
    join_words,
    normalize_name,
    pad_number,
    replace_word,
    slugify,
    split_lines,
    split_once,
    split_words,
    starts_and_ends,
    strip_affixes,
)


class TestCleaningAndCase(unittest.TestCase):
    def test_clean_text(self):
        self.assertEqual(clean_text("   muhammad   mohsin   nehan  "),
                         "muhammad mohsin nehan")
        self.assertEqual(clean_text(""), "")
        self.assertEqual(clean_text("   "), "")

    def test_normalize_name(self):
        self.assertEqual(normalize_name("  muhammad   mohsin nehan "),
                         "Muhammad Mohsin Nehan")

    def test_case_variants(self):
        self.assertEqual(case_variants("Python is Fun"), {
            "lower": "python is fun",
            "upper": "PYTHON IS FUN",
            "title": "Python Is Fun",
            "capitalized": "Python is fun",
            "swapped": "pYTHON IS fUN",
        })


class TestCheckingAndSearching(unittest.TestCase):
    def test_starts_and_ends(self):
        self.assertTrue(starts_and_ends("report.pdf", "report", ".pdf"))
        self.assertFalse(starts_and_ends("report.pdf", "notes", ".pdf"))
        self.assertFalse(starts_and_ends("report.pdf", "report", ".docx"))

    def test_find_word(self):
        self.assertEqual(find_word("I love Python programming", "Python"), 7)
        self.assertEqual(find_word("I love Python", "Java"), -1)

    def test_count_occurrences(self):
        self.assertEqual(count_occurrences("banana", "a"), 3)
        self.assertEqual(count_occurrences("banana", "z"), 0)

    def test_classify_text(self):
        self.assertEqual(classify_text("abc123"), {
            "is_alpha": False, "is_digit": False,
            "is_alnum": True, "is_space": False})
        self.assertTrue(classify_text("12345")["is_digit"])
        self.assertTrue(classify_text("Python")["is_alpha"])
        self.assertTrue(classify_text("   ")["is_space"])
        # The is... methods are False for an empty string.
        self.assertFalse(any(classify_text("").values()))


class TestReplacing(unittest.TestCase):
    def test_replace_word(self):
        self.assertEqual(replace_word("I like Java", "Java", "Python"),
                         "I like Python")
        self.assertEqual(replace_word("aaa", "a", "b"), "bbb")

    def test_strip_affixes(self):
        self.assertEqual(strip_affixes("www.example.com", "www.", ".com"),
                         "example")
        # Missing affixes are left alone instead of raising.
        self.assertEqual(strip_affixes("example", "www.", ".com"), "example")


class TestSplittingAndJoining(unittest.TestCase):
    def test_split_words_and_lines(self):
        self.assertEqual(split_words("one two three"), ["one", "two", "three"])
        self.assertEqual(split_lines("first\nsecond\nthird"),
                         ["first", "second", "third"])

    def test_join_words(self):
        self.assertEqual(join_words(["Python", "is", "fun"]), "Python is fun")
        self.assertEqual(join_words(["Python", "is", "fun"], "-"),
                         "Python-is-fun")
        self.assertEqual(join_words([]), "")

    def test_split_once(self):
        self.assertEqual(split_once("name=Mohsin", "="),
                         ("name", "=", "Mohsin"))
        self.assertEqual(split_once("no separator here", "="),
                         ("no separator here", "", ""))


class TestPaddingAndSlug(unittest.TestCase):
    def test_align_text(self):
        self.assertEqual(align_text("hi", 8), "   hi   ")
        self.assertEqual(align_text("hi", 8, "left"), "hi      ")
        self.assertEqual(align_text("hi", 8, "right"), "      hi")
        with self.assertRaises(ValueError):
            align_text("hi", 8, "middle")

    def test_pad_number(self):
        self.assertEqual(pad_number(7, 4), "0007")
        self.assertEqual(pad_number(12345, 4), "12345")

    def test_slugify(self):
        self.assertEqual(slugify("My First Python Post"),
                         "my-first-python-post")
        self.assertEqual(slugify("  Hello   World "), "hello-world")


if __name__ == "__main__":
    unittest.main()
