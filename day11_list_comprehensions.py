"""Day 11: List Comprehensions.

A list comprehension builds a new list in one readable expression:

    [expression for item in iterable if condition]

It replaces the common pattern of starting with an empty list and
appending inside a ``for`` loop. This module covers:

- Basic mapping: transform every item
- Filtering: keep only items that pass a condition
- Conditional expressions: choose a value with ``x if cond else y``
- Nested comprehensions: flattening and working with grids
- Set and dictionary comprehensions, the same idea for ``{}``

Run this file directly to see a short demo:

    python day11_list_comprehensions.py
"""

from __future__ import annotations


def squares(n: int) -> list[int]:
    """Return the squares of the numbers from 1 to *n* inclusive."""
    return [number * number for number in range(1, n + 1)]


def double_all(numbers: list[int]) -> list[int]:
    """Return a new list with every number doubled."""
    return [number * 2 for number in numbers]


def even_numbers(numbers: list[int]) -> list[int]:
    """Return only the even numbers, keeping their original order."""
    return [number for number in numbers if number % 2 == 0]


def odd_numbers(numbers: list[int]) -> list[int]:
    """Return only the odd numbers, keeping their original order."""
    return [number for number in numbers if number % 2 != 0]


def positive_squares(numbers: list[int]) -> list[int]:
    """Square only the positive numbers (filter, then transform)."""
    return [number * number for number in numbers if number > 0]


def uppercase_words(words: list[str]) -> list[str]:
    """Return every word converted to upper case."""
    return [word.upper() for word in words]


def word_lengths(words: list[str]) -> list[int]:
    """Return the length of every word."""
    return [len(word) for word in words]


def long_words(words: list[str], minimum: int = 5) -> list[str]:
    """Return the words with at least *minimum* characters."""
    return [word for word in words if len(word) >= minimum]


def label_numbers(numbers: list[int]) -> list[str]:
    """Label each number 'even' or 'odd' with a conditional expression.

    Unlike a filter, nothing is dropped: every input produces one
    output, chosen by ``value_if_true if condition else value_if_false``.
    """
    return ["even" if number % 2 == 0 else "odd" for number in numbers]


def pass_or_fail(marks: list[int], pass_mark: int = 50) -> list[str]:
    """Return 'Pass' or 'Fail' for each mark."""
    return ["Pass" if mark >= pass_mark else "Fail" for mark in marks]


def flatten(matrix: list[list[int]]) -> list[int]:
    """Flatten a list of lists into one list with a nested comprehension.

    The loops read left to right, exactly like nested ``for`` loops:
    first ``for row in matrix``, then ``for value in row``.
    """
    return [value for row in matrix for value in row]


def multiplication_pairs(limit: int) -> list[tuple[int, int, int]]:
    """Return (a, b, a * b) for every pair of numbers up to *limit*."""
    return [
        (a, b, a * b)
        for a in range(1, limit + 1)
        for b in range(1, limit + 1)
    ]


def transpose(matrix: list[list[int]]) -> list[list[int]]:
    """Transpose a grid so rows become columns and columns become rows."""
    if not matrix:
        return []
    return [[row[column] for row in matrix]
            for column in range(len(matrix[0]))]


def vowels_in(text: str) -> set[str]:
    """Return the set of vowels that appear in *text* (set comprehension)."""
    return {letter.lower() for letter in text if letter.lower() in "aeiou"}


def unique_lengths(words: list[str]) -> set[int]:
    """Return the distinct word lengths (duplicates removed by the set)."""
    return {len(word) for word in words}


def square_map(n: int) -> dict[int, int]:
    """Map each number from 1 to *n* to its square (dict comprehension)."""
    return {number: number * number for number in range(1, n + 1)}


def word_length_map(words: list[str]) -> dict[str, int]:
    """Map each word to its length."""
    return {word: len(word) for word in words}


def main() -> None:
    """Print a short demonstration of list comprehensions."""
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    words = ["python", "code", "practice", "daily", "learn"]

    print("Numbers:       ", numbers)
    print("Squares 1-5:   ", squares(5))
    print("Doubled:       ", double_all(numbers))
    print("Even numbers:  ", even_numbers(numbers))
    print("Odd numbers:   ", odd_numbers(numbers))
    print("Labels:        ", label_numbers(numbers[:5]))
    print("Words:         ", words)
    print("Uppercase:     ", uppercase_words(words))
    print("Word lengths:  ", word_lengths(words))
    print("Long words:    ", long_words(words))
    print("Pass / Fail:   ", pass_or_fail([72, 45, 90, 50, 31]))
    print("Flattened:     ", flatten([[1, 2], [3, 4], [5]]))
    print("Transposed:    ", transpose([[1, 2, 3], [4, 5, 6]]))
    print("Vowels:        ", sorted(vowels_in("List Comprehensions")))
    print("Square map:    ", square_map(5))
    print("Word map:      ", word_length_map(words))


if __name__ == "__main__":
    main()
