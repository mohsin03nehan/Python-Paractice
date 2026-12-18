"""Tests for Day 14: Modules and Imports."""

import math
import os
import unittest

import day14_modules_and_imports as day14
from day14_modules_and_imports import (
    average,
    circle_area,
    factorial_value,
    greatest_common_divisor,
    hypotenuse,
    is_main_module,
    join_path_parts,
    load_module,
    module_attribute,
    module_name,
    public_names,
    python_version,
    square_root,
)


class TestModulesAndImports(unittest.TestCase):
    def test_circle_area_uses_math_pi(self):
        self.assertAlmostEqual(circle_area(1), math.pi)
        self.assertAlmostEqual(circle_area(2), math.pi * 4)
        self.assertEqual(circle_area(0), 0)

    def test_circle_area_rejects_negative_radius(self):
        with self.assertRaises(ValueError):
            circle_area(-1)

    def test_hypotenuse(self):
        self.assertEqual(hypotenuse(3, 4), 5.0)
        self.assertEqual(hypotenuse(0, 0), 0.0)

    def test_square_root_from_import(self):
        self.assertEqual(square_root(81), 9.0)
        self.assertEqual(square_root(0), 0.0)

    def test_square_root_rejects_negative(self):
        with self.assertRaises(ValueError):
            square_root(-4)

    def test_factorial_via_alias(self):
        self.assertEqual(factorial_value(0), 1)
        self.assertEqual(factorial_value(5), 120)

    def test_factorial_rejects_negative(self):
        with self.assertRaises(ValueError):
            factorial_value(-1)

    def test_greatest_common_divisor(self):
        self.assertEqual(greatest_common_divisor(24, 36), 12)
        self.assertEqual(greatest_common_divisor(7, 5), 1)

    def test_average_with_statistics_module(self):
        self.assertEqual(average([10, 20, 30]), 20)
        self.assertEqual(average([5]), 5)

    def test_average_rejects_empty_list(self):
        with self.assertRaises(ValueError):
            average([])

    def test_join_path_parts(self):
        self.assertEqual(
            join_path_parts("folder", "notes.txt"),
            os.path.join("folder", "notes.txt"),
        )

    def test_python_version(self):
        major, minor = python_version()
        self.assertEqual(major, 3)
        self.assertGreaterEqual(minor, 0)

    def test_module_name_when_imported(self):
        # Imported by the tests, so __name__ is the module name,
        # not "__main__" — the demo guard keeps main() from running.
        self.assertEqual(module_name(), "day14_modules_and_imports")
        self.assertFalse(is_main_module())

    def test_is_main_module(self):
        self.assertTrue(is_main_module("__main__"))
        self.assertFalse(is_main_module("day14_modules_and_imports"))

    def test_public_names_of_this_module(self):
        names = public_names()
        self.assertIn("circle_area", names)
        self.assertIn("main", names)
        self.assertTrue(all(not name.startswith("_") for name in names))
        self.assertEqual(names, sorted(names))

    def test_public_names_of_another_module(self):
        self.assertIn("pi", public_names(math))
        self.assertIn("sqrt", public_names(math))

    def test_all_declares_public_api(self):
        for name in day14.__all__:
            self.assertTrue(hasattr(day14, name), name)

    def test_load_module_at_runtime(self):
        loaded = load_module("math")
        self.assertIs(loaded, math)

    def test_load_missing_module_raises(self):
        with self.assertRaises(ModuleNotFoundError):
            load_module("no_such_module_xyz")

    def test_module_attribute(self):
        self.assertAlmostEqual(module_attribute("math", "pi"), math.pi)
        self.assertEqual(module_attribute("math", "missing", "fallback"), "fallback")
        self.assertIsNone(module_attribute("math", "missing"))


if __name__ == "__main__":
    unittest.main()
