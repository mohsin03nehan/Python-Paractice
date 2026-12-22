"""Tests for Day 18: Generators."""

import types
import unittest

from day18_generators import (
    chunked,
    count_forever,
    count_up_to,
    even_numbers,
    fibonacci,
    flatten,
    non_empty_lines,
    running_total,
    squares,
    take,
)


class TestCountUpTo(unittest.TestCase):
    def test_yields_one_to_limit(self):
        self.assertEqual(list(count_up_to(5)), [1, 2, 3, 4, 5])

    def test_zero_and_negative_limits_yield_nothing(self):
        self.assertEqual(list(count_up_to(0)), [])
        self.assertEqual(list(count_up_to(-3)), [])

    def test_returns_a_generator_and_steps_with_next(self):
        counter = count_up_to(2)
        self.assertIsInstance(counter, types.GeneratorType)
        self.assertEqual(next(counter), 1)
        self.assertEqual(next(counter), 2)
        with self.assertRaises(StopIteration):
            next(counter)

    def test_each_call_is_independent(self):
        first = count_up_to(3)
        second = count_up_to(3)
        self.assertEqual(next(first), 1)
        self.assertEqual(next(first), 2)
        # The second generator has its own state and starts fresh.
        self.assertEqual(list(second), [1, 2, 3])


class TestEndlessGenerators(unittest.TestCase):
    def test_count_forever_with_take(self):
        self.assertEqual(take(5, count_forever()), [1, 2, 3, 4, 5])
        self.assertEqual(take(3, count_forever(10)), [10, 11, 12])

    def test_fibonacci_first_values(self):
        self.assertEqual(
            take(8, fibonacci()), [0, 1, 1, 2, 3, 5, 8, 13]
        )

    def test_fibonacci_keeps_going(self):
        values = take(15, fibonacci())
        self.assertEqual(values[-1], 377)

    def test_take_more_than_available(self):
        self.assertEqual(take(10, count_up_to(3)), [1, 2, 3])
        self.assertEqual(take(0, count_forever()), [])

    def test_take_rejects_negative_count(self):
        with self.assertRaises(ValueError):
            take(-1, count_forever())


class TestLazyPipelines(unittest.TestCase):
    def test_squares(self):
        self.assertEqual(list(squares([1, 2, 3, 4])), [1, 4, 9, 16])
        self.assertEqual(list(squares([])), [])

    def test_even_numbers(self):
        self.assertEqual(
            list(even_numbers(range(1, 11))), [2, 4, 6, 8, 10]
        )

    def test_pipeline_over_endless_source_stays_lazy(self):
        # If this were not lazy, it would never finish: the source
        # is endless, but only 4 results are ever asked for.
        pipeline = squares(even_numbers(count_forever(1)))
        self.assertEqual(take(4, pipeline), [4, 16, 36, 64])

    def test_generator_is_exhausted_after_one_pass(self):
        gen = squares([1, 2, 3])
        self.assertEqual(list(gen), [1, 4, 9])
        # A generator cannot be restarted; a second pass is empty.
        self.assertEqual(list(gen), [])


class TestYieldFromAndChunking(unittest.TestCase):
    def test_flatten(self):
        self.assertEqual(
            list(flatten([[1, 2], [3], [4, 5, 6]])),
            [1, 2, 3, 4, 5, 6],
        )
        self.assertEqual(list(flatten([])), [])
        self.assertEqual(list(flatten([[], [1], []])), [1])

    def test_flatten_strings(self):
        self.assertEqual(list(flatten(["ab", "cd"])), ["a", "b", "c", "d"])

    def test_chunked_exact_and_remainder(self):
        self.assertEqual(
            list(chunked(range(1, 7), 2)), [[1, 2], [3, 4], [5, 6]]
        )
        self.assertEqual(
            list(chunked(range(1, 8), 3)), [[1, 2, 3], [4, 5, 6], [7]]
        )
        self.assertEqual(list(chunked([], 3)), [])

    def test_chunked_works_on_a_generator(self):
        self.assertEqual(
            list(chunked(count_up_to(5), 2)), [[1, 2], [3, 4], [5]]
        )

    def test_chunked_rejects_bad_size(self):
        with self.assertRaises(ValueError):
            list(chunked([1, 2, 3], 0))
        with self.assertRaises(ValueError):
            list(chunked([1, 2, 3], -2))


class TestLinesAndSend(unittest.TestCase):
    def test_non_empty_lines_strips_and_skips_blanks(self):
        lines = ["  hello ", "", "   ", "world  ", "\n"]
        self.assertEqual(list(non_empty_lines(lines)), ["hello", "world"])

    def test_running_total_with_send(self):
        totals = running_total()
        self.assertEqual(next(totals), 0)  # prime it
        self.assertEqual(totals.send(10), 10)
        self.assertEqual(totals.send(5), 15)
        self.assertEqual(totals.send(20), 35)

    def test_running_total_ignores_none(self):
        totals = running_total()
        next(totals)
        self.assertEqual(totals.send(7), 7)
        # A plain next() sends None; the total should not change.
        self.assertEqual(next(totals), 7)


if __name__ == "__main__":
    unittest.main()
