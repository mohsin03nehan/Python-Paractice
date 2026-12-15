"""Tests for Day 11: List Comprehensions.

Run from the repository root:

    python -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from day11_list_comprehensions import (
    double_all,
    even_numbers,
    flatten,
    label_numbers,
    long_words,
    multiplication_pairs,
    odd_numbers,
    pass_or_fail,
    positive_squares,
    square_map,
    squares,
    transpose,
    unique_lengths,
    uppercase_words,
    vowels_in,
    word_length_map,
    word_lengths,
)


class TestMapping(unittest.TestCase):
    def test_squares(self):
        self.assertEqual(squares(5), [1, 4, 9, 16, 25])
        self.assertEqual(squares(1), [1])
        self.assertEqual(squares(0), [])

    def test_double_all(self):
        self.assertEqual(double_all([1, 2, 3]), [2, 4, 6])
        self.assertEqual(double_all([]), [])

    def test_uppercase_words(self):
        self.assertEqual(uppercase_words(["python", "code"]),
                         ["PYTHON", "CODE"])

    def test_word_lengths(self):
        self.assertEqual(word_lengths(["python", "code", "a"]), [6, 4, 1])
        self.assertEqual(word_lengths([]), [])


class TestFiltering(unittest.TestCase):
    def test_even_numbers(self):
        self.assertEqual(even_numbers([1, 2, 3, 4, 5, 6]), [2, 4, 6])
        self.assertEqual(even_numbers([1, 3, 5]), [])

    def test_odd_numbers(self):
        self.assertEqual(odd_numbers([1, 2, 3, 4, 5, 6]), [1, 3, 5])

    def test_positive_squares(self):
        self.assertEqual(positive_squares([-2, 0, 3, 4]), [9, 16])

    def test_long_words(self):
        words = ["python", "code", "practice", "daily"]
        self.assertEqual(long_words(words), ["python", "practice", "daily"])
        self.assertEqual(long_words(words, minimum=7), ["practice"])
        self.assertEqual(long_words(words, minimum=20), [])


class TestConditionalExpressions(unittest.TestCase):
    def test_label_numbers(self):
        self.assertEqual(label_numbers([1, 2, 3, 4]),
                         ["odd", "even", "odd", "even"])
        self.assertEqual(label_numbers([]), [])

    def test_pass_or_fail(self):
        self.assertEqual(pass_or_fail([72, 45, 50]),
                         ["Pass", "Fail", "Pass"])
        self.assertEqual(pass_or_fail([60], pass_mark=70), ["Fail"])


class TestNestedComprehensions(unittest.TestCase):
    def test_flatten(self):
        self.assertEqual(flatten([[1, 2], [3, 4], [5]]), [1, 2, 3, 4, 5])
        self.assertEqual(flatten([]), [])
        self.assertEqual(flatten([[], [1]]), [1])

    def test_multiplication_pairs(self):
        self.assertEqual(multiplication_pairs(2),
                         [(1, 1, 1), (1, 2, 2), (2, 1, 2), (2, 2, 4)])
        self.assertEqual(multiplication_pairs(0), [])

    def test_transpose(self):
        self.assertEqual(transpose([[1, 2, 3], [4, 5, 6]]),
                         [[1, 4], [2, 5], [3, 6]])
        self.assertEqual(transpose([]), [])


class TestSetAndDictComprehensions(unittest.TestCase):
    def test_vowels_in(self):
        self.assertEqual(vowels_in("List Comprehensions"),
                         {"i", "o", "e"})
        self.assertEqual(vowels_in("rhythm"), set())

    def test_unique_lengths(self):
        self.assertEqual(unique_lengths(["code", "java", "python"]),
                         {4, 6})

    def test_square_map(self):
        self.assertEqual(square_map(4), {1: 1, 2: 4, 3: 9, 4: 16})
        self.assertEqual(square_map(0), {})

    def test_word_length_map(self):
        self.assertEqual(word_length_map(["python", "code"]),
                         {"python": 6, "code": 4})


if __name__ == "__main__":
    unittest.main()
