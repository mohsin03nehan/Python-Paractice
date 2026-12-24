"""Tests for Day 20: Lambda and Built-in Functions."""

import unittest

from day20_lambda_and_built_in_functions import (
    add_lists,
    all_positive,
    any_negative,
    apply_operation,
    curved_passing_scores,
    even_numbers,
    largest_and_smallest,
    long_words,
    make_multiplier,
    make_multipliers,
    numbered_names,
    pair_names_and_scores,
    passing_students,
    product,
    sort_by_length,
    sort_students_by_score,
    square,
    squares,
    to_uppercase,
    total_and_average,
    unzip_pairs,
    zip_to_dict,
)


class TestLambdaBasics(unittest.TestCase):
    def test_square_lambda(self):
        self.assertEqual(square(7), 49)
        self.assertEqual(square(0), 0)
        self.assertEqual(square(-3), 9)

    def test_make_multiplier_remembers_its_factor(self):
        triple = make_multiplier(3)
        double = make_multiplier(2)
        self.assertEqual(triple(5), 15)
        self.assertEqual(double(5), 10)

    def test_make_multipliers_each_keeps_its_own_factor(self):
        # Without the default-argument capture, all three would
        # multiply by the last factor (4) and give 40 every time.
        multipliers = make_multipliers([2, 3, 4])
        self.assertEqual([multiply(10) for multiply in multipliers], [20, 30, 40])

    def test_apply_operation_with_lambdas(self):
        self.assertEqual(apply_operation(6, 3, lambda a, b: a - b), 3)
        self.assertEqual(apply_operation(6, 3, lambda a, b: a * b), 18)
        self.assertEqual(apply_operation(6, 3, lambda a, b: a / b), 2.0)


class TestMap(unittest.TestCase):
    def test_squares(self):
        self.assertEqual(squares([1, 2, 3, 4]), [1, 4, 9, 16])
        self.assertEqual(squares([]), [])

    def test_to_uppercase(self):
        self.assertEqual(to_uppercase(["python", "is", "fun"]),
                         ["PYTHON", "IS", "FUN"])

    def test_add_lists_item_by_item(self):
        self.assertEqual(add_lists([1, 2, 3], [10, 20, 30]), [11, 22, 33])

    def test_add_lists_stops_at_the_shorter_list(self):
        self.assertEqual(add_lists([1, 2, 3], [10, 20]), [11, 22])

    def test_map_helpers_do_not_change_the_input(self):
        numbers = [1, 2, 3]
        squares(numbers)
        self.assertEqual(numbers, [1, 2, 3])


class TestFilter(unittest.TestCase):
    def test_even_numbers(self):
        self.assertEqual(even_numbers([1, 2, 3, 4, 5, 6]), [2, 4, 6])
        self.assertEqual(even_numbers([1, 3, 5]), [])

    def test_long_words(self):
        words = ["python", "is", "fun", "to", "learn"]
        self.assertEqual(long_words(words, 4), ["python", "learn"])
        self.assertEqual(long_words(words, 2), words)

    def test_passing_students_default_and_custom_threshold(self):
        students = [("Ali", 72), ("Sara", 91), ("Bilal", 45)]
        self.assertEqual(passing_students(students),
                         [("Ali", 72), ("Sara", 91)])
        self.assertEqual(passing_students(students, min_score=90),
                         [("Sara", 91)])


class TestZip(unittest.TestCase):
    def test_pair_names_and_scores(self):
        self.assertEqual(
            pair_names_and_scores(["Ali", "Sara"], [72, 91]),
            [("Ali", 72), ("Sara", 91)],
        )

    def test_zip_stops_at_the_shorter_sequence(self):
        self.assertEqual(pair_names_and_scores(["Ali", "Sara", "Bilal"], [72]),
                         [("Ali", 72)])

    def test_zip_to_dict(self):
        self.assertEqual(zip_to_dict(["a", "b"], [1, 2]), {"a": 1, "b": 2})

    def test_unzip_pairs_round_trip(self):
        pairs = [("Ali", 72), ("Sara", 91)]
        names, scores = unzip_pairs(pairs)
        self.assertEqual(names, ("Ali", "Sara"))
        self.assertEqual(scores, (72, 91))
        self.assertEqual(pair_names_and_scores(names, scores), pairs)

    def test_unzip_empty_list(self):
        self.assertEqual(unzip_pairs([]), ((), ()))


class TestSortedWithLambdaKey(unittest.TestCase):
    def test_sort_by_length(self):
        words = ["python", "is", "fun", "to", "learn"]
        self.assertEqual(sort_by_length(words),
                         ["is", "to", "fun", "learn", "python"])

    def test_sort_by_length_is_stable_and_does_not_mutate(self):
        words = ["bb", "aa", "c"]
        self.assertEqual(sort_by_length(words), ["c", "bb", "aa"])
        self.assertEqual(words, ["bb", "aa", "c"])

    def test_sort_students_by_score_highest_first(self):
        students = [("Ali", 72), ("Sara", 91), ("Bilal", 45)]
        self.assertEqual(
            sort_students_by_score(students),
            [("Sara", 91), ("Ali", 72), ("Bilal", 45)],
        )


class TestEverydayBuiltIns(unittest.TestCase):
    def test_total_and_average(self):
        self.assertEqual(total_and_average([72, 91, 45]), (208, 208 / 3))
        self.assertEqual(total_and_average([10]), (10, 10.0))

    def test_total_and_average_rejects_empty(self):
        with self.assertRaises(ValueError):
            total_and_average([])

    def test_largest_and_smallest(self):
        self.assertEqual(largest_and_smallest([72, 91, 45]), (91, 45))

    def test_largest_and_smallest_rejects_empty(self):
        with self.assertRaises(ValueError):
            largest_and_smallest([])

    def test_all_positive_and_any_negative(self):
        self.assertTrue(all_positive([1, 2, 3]))
        self.assertFalse(all_positive([1, 0, 3]))
        self.assertTrue(any_negative([1, -2, 3]))
        self.assertFalse(any_negative([1, 2, 3]))

    def test_numbered_names(self):
        self.assertEqual(numbered_names(["Ali", "Sara"]),
                         [(1, "Ali"), (2, "Sara")])
        self.assertEqual(numbered_names(["Ali"], start=0), [(0, "Ali")])

    def test_product_with_reduce(self):
        self.assertEqual(product([2, 3, 4]), 24)
        self.assertEqual(product([5]), 5)
        self.assertEqual(product([]), 1)


class TestChainingMapAndFilter(unittest.TestCase):
    def test_curved_passing_scores(self):
        # 72+5 and 91+5 pass; 45+5 reaches exactly 50, so it passes too.
        self.assertEqual(curved_passing_scores([72, 91, 45]), [77, 96, 50])

    def test_curved_passing_scores_can_still_fail(self):
        self.assertEqual(curved_passing_scores([30, 44]), [])
        self.assertEqual(
            curved_passing_scores([80], bonus=0, min_score=90), []
        )


if __name__ == "__main__":
    unittest.main()
