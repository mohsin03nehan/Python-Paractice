"""Tests for Day 9: Functions.

Run from the repository root:

    python -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from day09_functions import (
    apply_to_each,
    average,
    describe_student,
    greet,
    is_even,
    make_counter,
    make_multiplier,
    min_and_max,
    power,
    total,
)


class TestParameters(unittest.TestCase):
    def test_greet_default_and_keyword(self):
        self.assertEqual(greet("Mohsin"), "Hello, Mohsin!")
        self.assertEqual(greet("Mohsin", greeting="Assalam-o-Alaikum"),
                         "Assalam-o-Alaikum, Mohsin!")

    def test_power_default_exponent(self):
        self.assertEqual(power(5), 25)
        self.assertEqual(power(2, 10), 1024)


class TestArgsAndKwargs(unittest.TestCase):
    def test_total_any_number_of_args(self):
        self.assertEqual(total(1, 2, 3, 4, 5), 15)
        self.assertEqual(total(), 0)
        self.assertEqual(total(7), 7)

    def test_average(self):
        self.assertEqual(average(92, 85, 88), 88.33333333333333)
        with self.assertRaises(ValueError):
            average()

    def test_describe_student_kwargs(self):
        self.assertEqual(
            describe_student("Mohsin", semester=7, city="Bahawalpur"),
            {"name": "Mohsin", "semester": 7, "city": "Bahawalpur"})
        self.assertEqual(describe_student("Ali"), {"name": "Ali"})


class TestReturnValues(unittest.TestCase):
    def test_min_and_max(self):
        self.assertEqual(min_and_max([78, 92, 65, 88]), (65, 92))
        with self.assertRaises(ValueError):
            min_and_max([])

    def test_is_even(self):
        self.assertTrue(is_even(10))
        self.assertFalse(is_even(7))


class TestFunctionsAsValues(unittest.TestCase):
    def test_apply_to_each(self):
        self.assertEqual(apply_to_each([1, 2, 3], make_multiplier(2)),
                         [2, 4, 6])

    def test_make_multiplier_closure(self):
        triple = make_multiplier(3)
        self.assertEqual(triple(7), 21)
        self.assertEqual(make_multiplier(10)(5), 50)

    def test_make_counter(self):
        counter = make_counter()
        self.assertEqual([counter(), counter(), counter()], [1, 2, 3])
        # A second counter has its own independent state.
        other = make_counter(100)
        self.assertEqual(other(), 101)
        self.assertEqual(counter(), 4)


if __name__ == "__main__":
    unittest.main()
