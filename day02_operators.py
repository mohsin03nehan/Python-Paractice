"""Day 2: Operators.

Python's operator families, practised through small safe functions:

- Arithmetic:    ``+  -  *  /  //  %  **``
- Comparison:    ``==  !=  >  <  >=  <=``
- Logical:       ``and  or  not``
- Membership:    ``in  not in``
- Bitwise:       ``&  |``

Division-style helpers raise ``ValueError`` on a zero divisor
instead of crashing with an unhandled ``ZeroDivisionError``.

Run this file directly to see a short demo:

    python day02_operators.py
"""

from __future__ import annotations


# --- Arithmetic operators -------------------------------------------------

def add(a: float, b: float) -> float:
    """Return ``a + b``."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return ``a - b``."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return ``a * b``."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return ``a / b`` (true division, always a float for ints).

    Raises:
        ValueError: if ``b`` is zero.
    """
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a / b


def floor_divide(a: int, b: int) -> int:
    """Return ``a // b`` -- division rounded down to a whole number."""
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a // b


def modulo(a: int, b: int) -> int:
    """Return ``a % b`` -- the remainder after division."""
    if b == 0:
        raise ValueError("cannot divide by zero")
    return a % b


def power(base: float, exponent: float) -> float:
    """Return ``base ** exponent``."""
    return base ** exponent


# --- Comparison and logical operators -------------------------------------

def is_even(number: int) -> bool:
    """Return True when *number* is even (remainder of ``% 2`` is 0)."""
    return number % 2 == 0


def in_range(value: float, low: float, high: float) -> bool:
    """Return True when ``low <= value <= high`` (chained comparison)."""
    if low > high:
        raise ValueError("low must not be greater than high")
    return low <= value <= high


def compare(a: float, b: float) -> str:
    """Describe how *a* compares to *b*: 'greater', 'smaller' or 'equal'."""
    if a > b:
        return "greater"
    if a < b:
        return "smaller"
    return "equal"


def can_vote(age: int, is_citizen: bool) -> bool:
    """Logical ``and``: both conditions must be true to vote."""
    return age >= 18 and is_citizen


# --- Membership and bitwise operators -------------------------------------

def contains(item: object, collection: object) -> bool:
    """Return True when *item* is a member of *collection* (``in``)."""
    return item in collection


def bitwise_and(a: int, b: int) -> int:
    """Return ``a & b`` -- bits that are 1 in both numbers."""
    return a & b


def bitwise_or(a: int, b: int) -> int:
    """Return ``a | b`` -- bits that are 1 in either number."""
    return a | b


# --- A practical mix -------------------------------------------------------

def percentage(part: float, whole: float) -> float:
    """Return *part* as a percentage of *whole*, e.g. 50.0 for half."""
    if whole == 0:
        raise ValueError("whole cannot be zero")
    return (part / whole) * 100


def average(numbers: list[float]) -> float:
    """Return the mean of *numbers* using ``sum`` and true division."""
    if not numbers:
        raise ValueError("cannot average an empty list")
    return sum(numbers) / len(numbers)


def main() -> None:
    """Print a short demo of every operator family in this module."""
    print("Arithmetic:  17 + 5 =", add(17, 5),
          "| 17 - 5 =", subtract(17, 5),
          "| 17 * 5 =", multiply(17, 5))
    print("Division:    17 / 5 =", divide(17, 5),
          "| 17 // 5 =", floor_divide(17, 5),
          "| 17 % 5 =", modulo(17, 5))
    print("Power:       2 ** 10 =", power(2, 10))
    print("Comparison:  10 vs 7 is", compare(10, 7),
          "| 42 is even:", is_even(42))
    print("Logical:     age 20, citizen -> can vote:", can_vote(20, True))
    print("Membership:  'Python' in skills:", contains("Python", ["Python", "Git"]))
    print("Bitwise:     12 & 10 =", bitwise_and(12, 10),
          "| 12 | 10 =", bitwise_or(12, 10))
    print("Percentage:  45 out of 60 =", percentage(45, 60), "%")
    print("Average:     [10, 20, 30] ->", average([10, 20, 30]))


if __name__ == "__main__":
    main()
