"""Tests for Day 21: Regular Expressions."""

import unittest

from day21_regular_expressions import (
    collapse_whitespace,
    count_word_occurrences,
    double_numbers,
    extract_emails,
    extract_hashtags,
    extract_integers,
    extract_mentions,
    extract_numbers,
    extract_quoted_text,
    find_words_starting_with,
    first_number,
    is_valid_email,
    is_valid_hex_color,
    is_valid_pin,
    is_valid_username,
    mask_digits,
    parse_date,
    split_words,
    starts_with_number,
    swap_first_and_last_name,
)


class TestEmailChecks(unittest.TestCase):
    def test_valid_emails(self):
        self.assertTrue(is_valid_email("mohsin@example.com"))
        self.assertTrue(is_valid_email("first.last+tag@sub.domain.co"))

    def test_invalid_emails(self):
        self.assertFalse(is_valid_email("not-an-email"))
        self.assertFalse(is_valid_email("missing@domain"))
        self.assertFalse(is_valid_email("@example.com"))
        self.assertFalse(is_valid_email("spaces in@example.com"))

    def test_fullmatch_rejects_trailing_junk(self):
        self.assertFalse(is_valid_email("a@b.com extra"))

    def test_extract_emails_from_text(self):
        text = "Mail ali@test.com or sara@site.org please"
        self.assertEqual(extract_emails(text), ["ali@test.com", "sara@site.org"])
        self.assertEqual(extract_emails("no emails here"), [])


class TestFullmatchValidators(unittest.TestCase):
    def test_username_length_and_characters(self):
        self.assertTrue(is_valid_username("mohsin_03"))
        self.assertTrue(is_valid_username("abc"))
        self.assertFalse(is_valid_username("ab"))
        self.assertFalse(is_valid_username("a" * 16))
        self.assertFalse(is_valid_username("has space"))
        self.assertFalse(is_valid_username("dash-name"))

    def test_pin_is_exactly_four_digits(self):
        self.assertTrue(is_valid_pin("1234"))
        self.assertFalse(is_valid_pin("123"))
        self.assertFalse(is_valid_pin("12345"))
        self.assertFalse(is_valid_pin("12a4"))

    def test_hex_color_six_or_three_digits(self):
        self.assertTrue(is_valid_hex_color("#4F46E5"))
        self.assertTrue(is_valid_hex_color("#fff"))
        self.assertTrue(is_valid_hex_color("#A1b2C3"))
        self.assertFalse(is_valid_hex_color("4F46E5"))
        self.assertFalse(is_valid_hex_color("#12345"))
        self.assertFalse(is_valid_hex_color("#GGGGGG"))


class TestExtractingNumbers(unittest.TestCase):
    def test_extract_numbers_includes_decimals(self):
        text = "Room 12 costs 1500.50, floor 3"
        self.assertEqual(extract_numbers(text), [12.0, 1500.50, 3.0])
        self.assertEqual(extract_numbers("no numbers"), [])

    def test_extract_integers_skips_decimal_parts(self):
        # The 14 in 3.14 must not appear on its own.
        self.assertEqual(extract_integers("pi is 3.14, room 12"), [12])
        self.assertEqual(extract_integers("He is in room 12."), [12])
        self.assertEqual(extract_integers("1, 22, 333"), [1, 22, 333])

    def test_first_number_searches_anywhere(self):
        self.assertEqual(first_number("Room 12, floor 3"), 12)
        self.assertIsNone(first_number("no digits"))

    def test_starts_with_number_only_checks_the_start(self):
        self.assertTrue(starts_with_number("3 chairs"))
        self.assertFalse(starts_with_number("Room 12"))


class TestExtractingTextShapes(unittest.TestCase):
    def test_hashtags(self):
        post = "Learning #python and #regex_101 today"
        self.assertEqual(extract_hashtags(post), ["#python", "#regex_101"])
        self.assertEqual(extract_hashtags("plain text"), [])

    def test_mentions_ignore_email_addresses(self):
        text = "Thanks @mohsin, mail ali@test.com"
        self.assertEqual(extract_mentions(text), ["@mohsin"])

    def test_quoted_text_returns_inside_only(self):
        text = 'She said "keep going" and "never stop"'
        self.assertEqual(extract_quoted_text(text), ["keep going", "never stop"])
        self.assertEqual(extract_quoted_text("nothing quoted"), [])


class TestParseDate(unittest.TestCase):
    def test_valid_date_named_groups(self):
        self.assertEqual(
            parse_date("25-12-2026"),
            {"day": 25, "month": 12, "year": 2026},
        )

    def test_wrong_shapes_return_none(self):
        self.assertIsNone(parse_date("2026-12-25"))
        self.assertIsNone(parse_date("5-12-2026"))
        self.assertIsNone(parse_date("25/12/2026"))
        self.assertIsNone(parse_date("not a date"))


class TestWordSearching(unittest.TestCase):
    def test_words_starting_with_letter_case_insensitive(self):
        text = "Python is pure fun, apple pie"
        self.assertEqual(
            find_words_starting_with(text, "p"),
            ["Python", "pure", "pie"],
        )

    def test_letter_must_be_single_alpha(self):
        with self.assertRaises(ValueError):
            find_words_starting_with("text", "py")
        with self.assertRaises(ValueError):
            find_words_starting_with("text", "3")

    def test_count_whole_word_only(self):
        # "cats" does not count; case does not matter.
        self.assertEqual(count_word_occurrences("Cat, cats and CAT", "cat"), 2)

    def test_count_escapes_regex_characters(self):
        self.assertEqual(count_word_occurrences("c++ and c++", "c++"), 2)

    def test_count_rejects_empty_word(self):
        with self.assertRaises(ValueError):
            count_word_occurrences("text", "")


class TestSubstitutions(unittest.TestCase):
    def test_mask_digits(self):
        self.assertEqual(mask_digits("Card 1234 5678"), "Card **** ****")
        self.assertEqual(mask_digits("pin 99", mask="#"), "pin ##")

    def test_collapse_whitespace(self):
        self.assertEqual(collapse_whitespace("  too   many\t spaces  "),
                         "too many spaces")

    def test_split_words_drops_punctuation(self):
        self.assertEqual(
            split_words("Hello, world! Python... is fun."),
            ["Hello", "world", "Python", "is", "fun"],
        )

    def test_double_numbers_with_function_replacement(self):
        self.assertEqual(
            double_numbers("Buy 3 apples and 12 oranges"),
            "Buy 6 apples and 24 oranges",
        )
        self.assertEqual(double_numbers("no numbers"), "no numbers")

    def test_swap_first_and_last_name(self):
        self.assertEqual(swap_first_and_last_name("Muhammad Mohsin"),
                         "Mohsin, Muhammad")

    def test_swap_leaves_other_shapes_unchanged(self):
        self.assertEqual(swap_first_and_last_name("Mohsin"), "Mohsin")
        self.assertEqual(
            swap_first_and_last_name("Muhammad Mohsin Nehan"),
            "Muhammad Mohsin Nehan",
        )


if __name__ == "__main__":
    unittest.main()
