"""Tests for Day 4: Conditionals.

Run from the repository root:

    python -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from day04_conditionals import (
    age_group,
    day_type,
    discount_rate,
    grade,
    is_leap_year,
    max_of_three,
    number_sign,
    password_strength,
    ticket_price,
)


class TestGrade(unittest.TestCase):
    def test_bands(self):
        self.assertEqual(grade(95), "A")
        self.assertEqual(grade(90), "A")
        self.assertEqual(grade(85), "B")
        self.assertEqual(grade(72), "C")
        self.assertEqual(grade(60), "D")
        self.assertEqual(grade(50), "E")
        self.assertEqual(grade(49), "F")
        self.assertEqual(grade(0), "F")

    def test_out_of_range_raises(self):
        for bad in (-1, 101):
            with self.assertRaises(ValueError):
                grade(bad)


class TestSignAndAge(unittest.TestCase):
    def test_number_sign(self):
        self.assertEqual(number_sign(5), "positive")
        self.assertEqual(number_sign(-5), "negative")
        self.assertEqual(number_sign(0), "zero")

    def test_age_group(self):
        self.assertEqual(age_group(8), "child")
        self.assertEqual(age_group(16), "teenager")
        self.assertEqual(age_group(30), "adult")
        self.assertEqual(age_group(65), "senior")
        with self.assertRaises(ValueError):
            age_group(-1)


class TestLeapYearAndMax(unittest.TestCase):
    def test_leap_year(self):
        self.assertTrue(is_leap_year(2024))   # divisible by 4
        self.assertFalse(is_leap_year(2023))
        self.assertTrue(is_leap_year(2000))   # divisible by 400
        self.assertFalse(is_leap_year(1900))  # century, not by 400

    def test_max_of_three(self):
        self.assertEqual(max_of_three(3, 9, 5), 9)
        self.assertEqual(max_of_three(10, 2, 7), 10)
        self.assertEqual(max_of_three(1, 2, 30), 30)
        self.assertEqual(max_of_three(5, 5, 5), 5)


class TestTicketAndPassword(unittest.TestCase):
    def test_ticket_price(self):
        self.assertEqual(ticket_price(3), 0)
        self.assertEqual(ticket_price(10), 300)
        self.assertEqual(ticket_price(25), 800)
        self.assertEqual(ticket_price(65), 500)
        with self.assertRaises(ValueError):
            ticket_price(-2)

    def test_password_strength(self):
        self.assertEqual(password_strength("abc"), "weak")
        self.assertEqual(password_strength("abc123"), "medium")
        self.assertEqual(password_strength("python1234"), "strong")
        self.assertEqual(password_strength("onlyletterslong"), "medium")


class TestDayTypeAndDiscount(unittest.TestCase):
    def test_day_type(self):
        self.assertEqual(day_type("Saturday"), "weekend")
        self.assertEqual(day_type(" sunday "), "weekend")
        self.assertEqual(day_type("Monday"), "weekday")
        with self.assertRaises(ValueError):
            day_type("Funday")

    def test_discount_rate(self):
        self.assertEqual(discount_rate(6000), 0.20)
        self.assertEqual(discount_rate(1500), 0.10)
        self.assertEqual(discount_rate(500), 0.0)
        with self.assertRaises(ValueError):
            discount_rate(-100)


if __name__ == "__main__":
    unittest.main()
