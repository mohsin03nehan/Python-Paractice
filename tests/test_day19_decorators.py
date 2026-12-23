"""Tests for Day 19: Decorators."""

import unittest

from day19_decorators import (
    add,
    add_prefix,
    count_calls,
    fibonacci,
    greet,
    greet_loudly_twice,
    measure_time,
    memoize,
    repeat,
    require_non_negative,
    square_root_area,
    uppercase,
)


class TestUppercase(unittest.TestCase):
    def test_greet_result_is_uppercase(self):
        self.assertEqual(greet("Mohsin"), "HELLO, MOHSIN")

    def test_wraps_preserves_name_and_docstring(self):
        self.assertEqual(greet.__name__, "greet")
        self.assertIn("greeting", greet.__doc__)

    def test_uppercase_on_a_new_function(self):
        @uppercase
        def whisper():
            return "quiet please"

        self.assertEqual(whisper(), "QUIET PLEASE")
        self.assertEqual(whisper.__name__, "whisper")


class TestDecoratorFactories(unittest.TestCase):
    def test_repeat_returns_one_result_per_run(self):
        @repeat(3)
        def ping():
            return "pong"

        self.assertEqual(ping(), ["pong", "pong", "pong"])

    def test_repeat_once(self):
        @repeat(1)
        def ping():
            return "pong"

        self.assertEqual(ping(), ["pong"])

    def test_repeat_rejects_zero_and_negative(self):
        with self.assertRaises(ValueError):
            repeat(0)
        with self.assertRaises(ValueError):
            repeat(-2)

    def test_add_prefix(self):
        @add_prefix("Result: ")
        def answer():
            return "42"

        self.assertEqual(answer(), "Result: 42")

    def test_stacked_decorators_apply_bottom_up(self):
        # uppercase runs first, then repeat collects two loud greetings.
        self.assertEqual(
            greet_loudly_twice("Ali"), ["HELLO, ALI", "HELLO, ALI"]
        )


class TestCountCalls(unittest.TestCase):
    def test_add_still_adds(self):
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 1), 0)

    def test_calls_are_counted_on_a_fresh_function(self):
        @count_calls
        def double(number):
            return number * 2

        self.assertEqual(double.calls, 0)
        self.assertEqual(double(4), 8)
        self.assertEqual(double(5), 10)
        self.assertEqual(double.calls, 2)


class TestMemoize(unittest.TestCase):
    def test_fibonacci_values(self):
        self.assertEqual(fibonacci(0), 0)
        self.assertEqual(fibonacci(1), 1)
        self.assertEqual(fibonacci(10), 55)
        self.assertEqual(fibonacci(20), 6765)

    def test_fibonacci_rejects_negative(self):
        with self.assertRaises(ValueError):
            fibonacci(-1)

    def test_repeat_call_uses_the_cache(self):
        calls = []

        @memoize
        def square(number):
            calls.append(number)
            return number * number

        self.assertEqual(square(4), 16)
        self.assertEqual(square(4), 16)
        # The body ran only once; the second call came from the cache.
        self.assertEqual(calls, [4])
        self.assertEqual(square(5), 25)
        self.assertEqual(calls, [4, 5])

    def test_keyword_arguments_are_cached_separately(self):
        @memoize
        def greet_person(name="friend"):
            return f"hello, {name}"

        self.assertEqual(greet_person(), "hello, friend")
        self.assertEqual(greet_person(name="Ali"), "hello, Ali")
        self.assertEqual(len(greet_person.cache), 2)


class TestRequireNonNegative(unittest.TestCase):
    def test_valid_call_passes_through(self):
        self.assertEqual(square_root_area(4), 16)
        self.assertEqual(square_root_area(0), 0)

    def test_negative_argument_is_rejected(self):
        with self.assertRaises(ValueError):
            square_root_area(-4)

    def test_keyword_and_mixed_arguments(self):
        @require_non_negative
        def label(name, amount=0):
            return f"{name}: {amount}"

        self.assertEqual(label("apples", amount=3), "apples: 3")
        with self.assertRaises(ValueError):
            label("apples", amount=-1)


class TestMeasureTime(unittest.TestCase):
    def test_result_unchanged_and_time_recorded(self):
        @measure_time
        def total(limit):
            return sum(range(1, limit + 1))

        self.assertIsNone(total.last_elapsed)
        self.assertEqual(total(100), 5050)
        self.assertIsNotNone(total.last_elapsed)
        self.assertGreaterEqual(total.last_elapsed, 0)


if __name__ == "__main__":
    unittest.main()
