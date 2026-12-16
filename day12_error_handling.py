"""Day 12: Error Handling (try/except).

Errors happen at runtime: dividing by zero, converting bad text to a
number, reading a missing key, or indexing past the end of a list.
Python lets us handle them gracefully instead of crashing:

    try:
        risky code
    except SomeError:
        what to do if it fails
    else:
        runs only when no error happened
    finally:
        always runs (cleanup)

This module covers:

- Catching specific exceptions (``ZeroDivisionError``, ``ValueError``,
  ``KeyError``, ``IndexError``, ``TypeError``)
- Returning a safe default instead of crashing
- ``try`` / ``except`` / ``else`` / ``finally`` together
- Raising our own errors with ``raise`` and a custom exception class
- Validating input and re-raising with a clearer message

Run this file directly to see a short demo:

    python day12_error_handling.py
"""

from __future__ import annotations


class InvalidAgeError(ValueError):
    """Raised when an age value is outside the sensible range."""


def safe_divide(a: float, b: float) -> float | None:
    """Return a / b, or None if *b* is zero instead of crashing."""
    try:
        return a / b
    except ZeroDivisionError:
        return None


def parse_int(text: str, default: int = 0) -> int:
    """Convert *text* to an int, returning *default* if it is not a number."""
    try:
        return int(text.strip())
    except (ValueError, AttributeError):
        return default


def parse_float(text: str, default: float = 0.0) -> float:
    """Convert *text* to a float, returning *default* on failure."""
    try:
        return float(text.strip())
    except (ValueError, AttributeError):
        return default


def get_item(items: list, index: int, default=None):
    """Return items[index], or *default* if the index is out of range."""
    try:
        return items[index]
    except (IndexError, TypeError):
        return default


def get_value(mapping: dict, key, default=None):
    """Return mapping[key], or *default* if the key is missing."""
    try:
        return mapping[key]
    except (KeyError, TypeError):
        return default


def average(numbers: list[float]) -> float:
    """Return the average, raising ValueError for an empty list.

    An empty average has no sensible default, so this function raises
    and lets the caller decide how to handle it.
    """
    if not numbers:
        raise ValueError("cannot average an empty list")
    return sum(numbers) / len(numbers)


def safe_average(numbers: list[float], default: float = 0.0) -> float:
    """Return the average, or *default* when the list is empty."""
    try:
        return average(numbers)
    except ValueError:
        return default


def validate_age(age: int) -> int:
    """Return *age* if it is between 0 and 150, else raise InvalidAgeError."""
    if not isinstance(age, int) or isinstance(age, bool):
        raise InvalidAgeError(f"age must be a whole number, got {age!r}")
    if age < 0 or age > 150:
        raise InvalidAgeError(f"age must be between 0 and 150, got {age}")
    return age


def describe_age(age: int) -> str:
    """Describe an age group, handling invalid ages with a message."""
    try:
        valid = validate_age(age)
    except InvalidAgeError as error:
        return f"Invalid age: {error}"
    else:
        # else runs only when validate_age succeeded
        if valid < 13:
            return "child"
        if valid < 20:
            return "teenager"
        if valid < 60:
            return "adult"
        return "senior"


def divide_with_report(a: float, b: float) -> str:
    """Show try/except/else/finally working together in one report."""
    try:
        result = a / b
    except ZeroDivisionError:
        return f"{a} / {b} failed: cannot divide by zero (finally ran)"
    else:
        return f"{a} / {b} = {result} (finally ran)"
    finally:
        # finally always runs; here it would be cleanup in real code.
        pass


def convert_all(texts: list[str]) -> list[int]:
    """Convert every numeric string to int, skipping the invalid ones."""
    numbers = []
    for text in texts:
        try:
            numbers.append(int(text.strip()))
        except (ValueError, AttributeError):
            continue
    return numbers


def first_number(texts: list[str]) -> int | None:
    """Return the first value that converts to int, or None if none do."""
    for text in texts:
        try:
            return int(text.strip())
        except (ValueError, AttributeError):
            continue
    return None


def percentage(part: float, whole: float) -> float:
    """Return part as a percentage of whole, raising on a zero whole."""
    if whole == 0:
        raise ZeroDivisionError("whole cannot be zero")
    return part / whole * 100


def safe_percentage(part: float, whole: float, default: float = 0.0) -> float:
    """Return the percentage, or *default* when whole is zero."""
    try:
        return percentage(part, whole)
    except ZeroDivisionError:
        return default


def main() -> None:
    """Print a short demonstration of error handling."""
    print("safe_divide(10, 2):   ", safe_divide(10, 2))
    print("safe_divide(10, 0):   ", safe_divide(10, 0))
    print("parse_int('42'):      ", parse_int("42"))
    print("parse_int('abc'):     ", parse_int("abc"))
    print("parse_float('3.14'):  ", parse_float("3.14"))
    print("get_item([10,20], 5): ", get_item([10, 20], 5, default="missing"))
    print("get_value({'a':1},'b'):", get_value({"a": 1}, "b", default=0))
    print("average([10,20,30]):  ", average([10, 20, 30]))
    print("safe_average([]):     ", safe_average([]))
    print("describe_age(25):     ", describe_age(25))
    print("describe_age(-5):     ", describe_age(-5))
    print("divide_with_report:   ", divide_with_report(10, 0))
    print("convert_all:          ", convert_all(["1", "x", "3", " 4 "]))
    print("first_number:         ", first_number(["x", "7", "9"]))
    print("safe_percentage(25,0):", safe_percentage(25, 0))


if __name__ == "__main__":
    main()
