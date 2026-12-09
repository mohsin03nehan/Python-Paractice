"""Tests for Day 5: Loops.

Run from the repository root:

    python -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from day05_loops import (
    count_vowels,
    factorial,
    fibonacci,
    first_power_of_two_over,
    fizzbuzz,
    indexed_names,
    is_prime,
    multiplication_table,
    pair_names_and_scores,
    star_triangle,
    sum_of_evens,
    sum_range,
    sum_until_zero,
)


class TestSumRangeAndFactorial(unittest.TestCase):
    def test_sum_range(self):
        self.assertEqual(sum_range(10), 55)
        self.assertEqual(sum_range(1), 1)
        self.assertEqual(sum_range(0), 0)
        with self.assertRaises(ValueError):
            sum_range(-3)

    def test_factorial(self):
        self.assertEqual(factorial(0), 1)
        self.assertEqual(factorial(1), 1)
        self.assertEqual(factorial(5), 120)
        self.assertEqual(factorial(6), 720)
        with self.assertRaises(ValueError):
            factorial(-1)


class TestCountVowelsAndTable(unittest.TestCase):
    def test_count_vowels(self):
        self.assertEqual(count_vowels("loops are fun"), 5)
        self.assertEqual(count_vowels("AEIOU"), 5)
        self.assertEqual(count_vowels("rhythm"), 0)
        self.assertEqual(count_vowels(""), 0)

    def test_multiplication_table(self):
        self.assertEqual(
            multiplication_table(3, 5),
            [(1, 3), (2, 6), (3, 9), (4, 12), (5, 15)],
        )
        self.assertEqual(multiplication_table(7), [(i, 7 * i) for i in range(1, 11)])
        with self.assertRaises(ValueError):
            multiplication_table(3, 0)


class TestWhileLoops(unittest.TestCase):
    def test_first_power_of_two_over(self):
        self.assertEqual(first_power_of_two_over(20), 32)
        self.assertEqual(first_power_of_two_over(16), 32)
        self.assertEqual(first_power_of_two_over(0), 1)
        self.assertEqual(first_power_of_two_over(1), 2)
        with self.assertRaises(ValueError):
            first_power_of_two_over(-1)

    def test_sum_until_zero(self):
        self.assertEqual(sum_until_zero([4, 5, 0, 9]), 9)
        self.assertEqual(sum_until_zero([1, 2, 3]), 6)
        self.assertEqual(sum_until_zero([0, 5]), 0)
        self.assertEqual(sum_until_zero([]), 0)


class TestFibonacciAndPrimes(unittest.TestCase):
    def test_fibonacci(self):
        self.assertEqual(fibonacci(0), [])
        self.assertEqual(fibonacci(1), [0])
        self.assertEqual(fibonacci(8), [0, 1, 1, 2, 3, 5, 8, 13])
        with self.assertRaises(ValueError):
            fibonacci(-2)

    def test_is_prime(self):
        for prime in (2, 3, 5, 7, 11, 17, 29):
            self.assertTrue(is_prime(prime), prime)
        for not_prime in (0, 1, 4, 9, 15, 21, 100):
            self.assertFalse(is_prime(not_prime), not_prime)


class TestBreakContinueAndNested(unittest.TestCase):
    def test_sum_of_evens(self):
        self.assertEqual(sum_of_evens(10), 30)
        self.assertEqual(sum_of_evens(1), 0)
        self.assertEqual(sum_of_evens(0), 0)

    def test_star_triangle(self):
        self.assertEqual(star_triangle(3), ["*", "**", "***"])
        self.assertEqual(star_triangle(0), [])
        with self.assertRaises(ValueError):
            star_triangle(-1)

    def test_fizzbuzz(self):
        expected = [
            "1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz",
            "11", "Fizz", "13", "14", "FizzBuzz",
        ]
        self.assertEqual(fizzbuzz(15), expected)


class TestEnumerateAndZip(unittest.TestCase):
    def test_indexed_names(self):
        self.assertEqual(
            indexed_names(["Ali", "Sara", "Bilal"]),
            ["1. Ali", "2. Sara", "3. Bilal"],
        )
        self.assertEqual(indexed_names([]), [])

    def test_pair_names_and_scores(self):
        self.assertEqual(
            pair_names_and_scores(["Ali", "Sara"], [85, 92]),
            ["Ali: 85", "Sara: 92"],
        )
        # zip stops at the shorter list
        self.assertEqual(
            pair_names_and_scores(["Ali", "Sara", "Bilal"], [85]),
            ["Ali: 85"],
        )


if __name__ == "__main__":
    unittest.main()
