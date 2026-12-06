"""Tests for Day 2: Operators.

Run from the repository root:

    python -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from day02_operators import (
    add,
    average,
    bitwise_and,
    bitwise_or,
    can_vote,
    compare,
    contains,
    divide,
    floor_divide,
    in_range,
    is_even,
    modulo,
    multiply,
    percentage,
    power,
    subtract,
)


class TestArithmetic(unittest.TestCase):
    def test_basic_operations(self):
        self.assertEqual(add(17, 5), 22)
        self.assertEqual(subtract(17, 5), 12)
        self.assertEqual(multiply(17, 5), 85)

    def test_division_family(self):
        self.assertEqual(divide(17, 5), 3.4)
        self.assertEqual(floor_divide(17, 5), 3)
        self.assertEqual(modulo(17, 5), 2)
        # Floor division rounds down, even for negatives.
        self.assertEqual(floor_divide(-17, 5), -4)

    def test_divide_by_zero_raises(self):
        for func in (divide, floor_divide, modulo):
            with self.assertRaises(ValueError):
                func(10, 0)

    def test_power(self):
        self.assertEqual(power(2, 10), 1024)
        self.assertEqual(power(9, 0.5), 3.0)


class TestComparisonAndLogical(unittest.TestCase):
    def test_is_even(self):
        self.assertTrue(is_even(42))
        self.assertFalse(is_even(7))

    def test_in_range(self):
        self.assertTrue(in_range(5, 1, 10))
        self.assertTrue(in_range(10, 1, 10))
        self.assertFalse(in_range(11, 1, 10))
        with self.assertRaises(ValueError):
            in_range(5, 10, 1)

    def test_compare(self):
        self.assertEqual(compare(10, 7), "greater")
        self.assertEqual(compare(3, 7), "smaller")
        self.assertEqual(compare(7, 7), "equal")

    def test_can_vote(self):
        self.assertTrue(can_vote(20, True))
        self.assertFalse(can_vote(16, True))
        self.assertFalse(can_vote(20, False))


class TestMembershipAndBitwise(unittest.TestCase):
    def test_contains(self):
        self.assertTrue(contains("Python", ["Python", "Git"]))
        self.assertFalse(contains("Java", ["Python", "Git"]))
        self.assertTrue(contains("ell", "hello"))

    def test_bitwise(self):
        self.assertEqual(bitwise_and(12, 10), 8)   # 1100 & 1010 = 1000
        self.assertEqual(bitwise_or(12, 10), 14)   # 1100 | 1010 = 1110


class TestPracticalMix(unittest.TestCase):
    def test_percentage(self):
        self.assertEqual(percentage(45, 60), 75.0)
        with self.assertRaises(ValueError):
            percentage(1, 0)

    def test_average(self):
        self.assertEqual(average([10, 20, 30]), 20.0)
        with self.assertRaises(ValueError):
            average([])


if __name__ == "__main__":
    unittest.main()
