"""Day 9: Functions.

Functions are reusable blocks of code: define once with ``def``, call
many times. This module covers the parts of functions every Python
developer uses daily:

- Parameters, arguments and return values
- Default values and keyword arguments
- ``*args`` (any number of positional arguments) and ``**kwargs``
  (any number of keyword arguments)
- Returning multiple values as a tuple
- Docstrings and type hints that document a function
- Functions as values: passing a function into another function
- Closures: a function that remembers values from where it was made

Run this file directly to see a short demo:

    python day09_functions.py
"""

from __future__ import annotations

from collections.abc import Callable


def greet(name: str, greeting: str = "Hello") -> str:
    """Return a greeting; *greeting* has a default value."""
    return f"{greeting}, {name}!"


def power(base: float, exponent: int = 2) -> float:
    """Return *base* raised to *exponent* (squared by default)."""
    return base ** exponent


def total(*numbers: float) -> float:
    """Return the sum of any number of arguments (``*args``)."""
    return sum(numbers)


def average(*numbers: float) -> float:
    """Return the average of the arguments.

    Raises:
        ValueError: if no numbers are given.
    """
    if not numbers:
        raise ValueError("average needs at least one number")
    return sum(numbers) / len(numbers)


def describe_student(name: str, **details: object) -> dict:
    """Build a student record from a name plus any keyword details.

    ``**kwargs`` collects extra named arguments into a dictionary:
    describe_student("Ali", semester=7, city="Bahawalpur").
    """
    return {"name": name, **details}


def min_and_max(numbers: list[float]) -> tuple[float, float]:
    """Return (smallest, largest) -- functions can return many values.

    Raises:
        ValueError: if the list is empty.
    """
    if not numbers:
        raise ValueError("cannot take min/max of an empty list")
    return min(numbers), max(numbers)


def apply_to_each(numbers: list[float],
                  operation: Callable[[float], float]) -> list[float]:
    """Apply *operation* to every number and return the new list.

    Functions are values in Python, so a function can be passed
    into another function like any other argument.
    """
    return [operation(number) for number in numbers]


def make_multiplier(factor: float) -> Callable[[float], float]:
    """Return a function that multiplies its input by *factor*.

    This is a closure: the returned function remembers *factor*
    even after make_multiplier has finished running.
    """

    def multiply(number: float) -> float:
        return number * factor

    return multiply


def make_counter(start: int = 0) -> Callable[[], int]:
    """Return a counter function; each call returns the next number."""

    def count() -> int:
        nonlocal start
        start += 1
        return start

    return count


def is_even(number: int) -> bool:
    """Return True if *number* is even (a small, single-purpose helper)."""
    return number % 2 == 0


def main() -> None:
    """Print a short demo of every function idea in this module."""
    print(greet("Mohsin"))
    print(greet("Mohsin", greeting="Assalam-o-Alaikum"))
    print("5 squared:", power(5), "| 2 to the power 10:", power(2, 10))
    print("Total of 1..5:", total(1, 2, 3, 4, 5))
    print("Average of marks:", average(92, 85, 88))
    print("Student:", describe_student("Mohsin", semester=7,
                                       city="Bahawalpur"))
    smallest, largest = min_and_max([78, 92, 65, 88])
    print("Smallest:", smallest, "| Largest:", largest)

    print("Doubled:", apply_to_each([1, 2, 3], make_multiplier(2)))
    triple = make_multiplier(3)
    print("Triple of 7:", triple(7))

    counter = make_counter()
    print("Counter:", counter(), counter(), counter())
    print("Is 10 even?", is_even(10), "| Is 7 even?", is_even(7))


if __name__ == "__main__":
    main()
