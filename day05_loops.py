"""Day 5: Loops (for / while).

Loops repeat work without repeating code. This module practises:

- ``for`` loops over ``range`` and over sequences
- ``while`` loops with a changing condition
- ``break`` (stop the loop early) and ``continue`` (skip one round)
- The ``for ... else`` / ``while ... else`` clause (runs when no break happened)
- Nested loops (a loop inside another loop)
- ``enumerate`` and ``zip`` for looping with an index or in pairs

Run this file directly to see a short demo:

    python day05_loops.py
"""

from __future__ import annotations


def sum_range(n: int) -> int:
    """Return 1 + 2 + ... + n using a ``for`` loop over ``range``.

    Raises:
        ValueError: if n is negative.
    """
    if n < 0:
        raise ValueError("n cannot be negative")
    total = 0
    for number in range(1, n + 1):
        total += number
    return total


def factorial(n: int) -> int:
    """Return n! using a ``while`` loop.

    Raises:
        ValueError: if n is negative.
    """
    if n < 0:
        raise ValueError("n cannot be negative")
    result = 1
    counter = 2
    while counter <= n:
        result *= counter
        counter += 1
    return result


def count_vowels(text: str) -> int:
    """Count the vowels (a, e, i, o, u) in *text* with a ``for`` loop."""
    vowels = "aeiou"
    count = 0
    for char in text.lower():
        if char in vowels:
            count += 1
    return count


def multiplication_table(number: int, up_to: int = 10) -> list[tuple[int, int]]:
    """Return the multiplication table of *number* as (multiplier, product) pairs.

    Raises:
        ValueError: if up_to is smaller than 1.
    """
    if up_to < 1:
        raise ValueError("up_to must be at least 1")
    table = []
    for multiplier in range(1, up_to + 1):
        table.append((multiplier, number * multiplier))
    return table


def first_power_of_two_over(limit: int) -> int:
    """Return the smallest power of two greater than *limit* (``while`` loop).

    Raises:
        ValueError: if limit is negative.
    """
    if limit < 0:
        raise ValueError("limit cannot be negative")
    power = 1
    while power <= limit:
        power *= 2
    return power


def fibonacci(n: int) -> list[int]:
    """Return the first *n* Fibonacci numbers using a ``for`` loop.

    Raises:
        ValueError: if n is negative.
    """
    if n < 0:
        raise ValueError("n cannot be negative")
    sequence = []
    a, b = 0, 1
    for _ in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence


def is_prime(number: int) -> bool:
    """Return True if *number* is prime, using ``for ... else``.

    The ``else`` runs only when the loop finishes without ``break``,
    which means no divisor was found.
    """
    if number < 2:
        return False
    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            break
    else:
        return True
    return False


def sum_until_zero(numbers: list[int]) -> int:
    """Add numbers until the first 0 appears (``break`` demo).

    A 0 acts as the stop signal and is not added to the total.
    """
    total = 0
    index = 0
    while index < len(numbers):
        if numbers[index] == 0:
            break
        total += numbers[index]
        index += 1
    return total


def sum_of_evens(limit: int) -> int:
    """Return the sum of all even numbers from 1 to *limit* (``continue`` demo).

    Odd numbers are skipped with ``continue`` instead of being added.
    """
    total = 0
    for number in range(1, limit + 1):
        if number % 2 != 0:
            continue
        total += number
    return total


def star_triangle(rows: int) -> list[str]:
    """Return a right-angled triangle of ``*`` built with nested loops.

    Raises:
        ValueError: if rows is negative.
    """
    if rows < 0:
        raise ValueError("rows cannot be negative")
    lines = []
    for row in range(1, rows + 1):
        line = ""
        for _ in range(row):
            line += "*"
        lines.append(line)
    return lines


def fizzbuzz(limit: int) -> list[str]:
    """Return the classic FizzBuzz list for 1..limit.

    Multiples of 3 become "Fizz", of 5 become "Buzz", of both become
    "FizzBuzz", and everything else stays its number as a string.
    """
    result = []
    for number in range(1, limit + 1):
        if number % 3 == 0 and number % 5 == 0:
            result.append("FizzBuzz")
        elif number % 3 == 0:
            result.append("Fizz")
        elif number % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(number))
    return result


def indexed_names(names: list[str]) -> list[str]:
    """Number each name starting from 1, using ``enumerate``."""
    return [f"{index}. {name}" for index, name in enumerate(names, start=1)]


def pair_names_and_scores(names: list[str], scores: list[int]) -> list[str]:
    """Pair names with scores using ``zip``; extra items are ignored."""
    return [f"{name}: {score}" for name, score in zip(names, scores)]


def main() -> None:
    """Print a short demo of every loop form in this module."""
    print("Sum of 1..10:", sum_range(10))
    print("Factorial of 5:", factorial(5))
    print("Vowels in 'loops are fun':", count_vowels("loops are fun"))
    print("Table of 3:", multiplication_table(3, 5))
    print("First power of two over 20:", first_power_of_two_over(20))
    print("First 8 Fibonacci numbers:", fibonacci(8))
    print("Is 17 prime?", is_prime(17))
    print("Sum until zero [4, 5, 0, 9]:", sum_until_zero([4, 5, 0, 9]))
    print("Sum of evens up to 10:", sum_of_evens(10))
    print("Star triangle:")
    for line in star_triangle(4):
        print(" ", line)
    print("FizzBuzz up to 15:", fizzbuzz(15))
    print("Indexed:", indexed_names(["Ali", "Sara", "Bilal"]))
    print("Paired:", pair_names_and_scores(["Ali", "Sara"], [85, 92]))


if __name__ == "__main__":
    main()
