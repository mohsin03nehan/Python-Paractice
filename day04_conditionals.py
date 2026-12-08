"""Day 4: Conditionals (if / elif / else).

Conditionals let a program choose what to do based on a condition.
This module practises every form:

- ``if`` / ``elif`` / ``else`` chains
- Nested conditionals
- The ternary (conditional) expression: ``a if condition else b``
- ``match`` / ``case`` (Python 3.10+), Python's structural pattern matching

Run this file directly to see a short demo:

    python day04_conditionals.py
"""

from __future__ import annotations


def grade(marks: float) -> str:
    """Return the letter grade for *marks* (0-100) using an if/elif chain.

    Raises:
        ValueError: if marks are outside 0-100.
    """
    if not 0 <= marks <= 100:
        raise ValueError("marks must be between 0 and 100")
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    elif marks >= 50:
        return "E"
    else:
        return "F"


def number_sign(number: float) -> str:
    """Return 'positive', 'negative' or 'zero' for *number*."""
    if number > 0:
        return "positive"
    elif number < 0:
        return "negative"
    else:
        return "zero"


def age_group(age: int) -> str:
    """Return the life-stage group for *age* using nested ranges.

    Raises:
        ValueError: if age is negative.
    """
    if age < 0:
        raise ValueError("age cannot be negative")
    if age < 13:
        return "child"
    elif age < 20:
        return "teenager"
    elif age < 60:
        return "adult"
    else:
        return "senior"


def is_leap_year(year: int) -> bool:
    """Return True for a leap year (nested divisible-by rules).

    A year is a leap year when it is divisible by 4, except century
    years, which must be divisible by 400.
    """
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0


def max_of_three(a: float, b: float, c: float) -> float:
    """Return the largest of three numbers using nested conditionals."""
    if a >= b:
        return a if a >= c else c
    return b if b >= c else c


def ticket_price(age: int) -> int:
    """Return a cinema ticket price in PKR based on age tiers.

    Children under 5 are free, 5-12 pay the child price, students of
    any age would need an ID (not modelled here), adults pay full
    price and seniors get a discount.
    """
    if age < 0:
        raise ValueError("age cannot be negative")
    if age < 5:
        return 0
    elif age <= 12:
        return 300
    elif age >= 60:
        return 500
    else:
        return 800


def password_strength(password: str) -> str:
    """Rate a password 'weak', 'medium' or 'strong'.

    Strong means at least 10 characters with both letters and digits;
    medium means at least 6 characters with both letters and digits,
    or at least 10 characters of letters only.
    """
    has_letter = any(char.isalpha() for char in password)
    has_digit = any(char.isdigit() for char in password)
    if len(password) >= 10 and has_letter and has_digit:
        return "strong"
    elif len(password) >= 6 and has_letter and has_digit:
        return "medium"
    elif len(password) >= 10:
        return "medium"
    else:
        return "weak"


def day_type(day_name: str) -> str:
    """Return 'weekend' or 'weekday' for a day name, using match/case.

    Raises:
        ValueError: if the name is not a day of the week.
    """
    match day_name.strip().lower():
        case "saturday" | "sunday":
            return "weekend"
        case "monday" | "tuesday" | "wednesday" | "thursday" | "friday":
            return "weekday"
        case _:
            raise ValueError(f"not a day of the week: {day_name!r}")


def discount_rate(total: float) -> float:
    """Return the discount fraction for a shopping *total* (ternary demo).

    Orders of 5000 or more get 20% off, orders of 1000 or more get
    10% off, everything else gets no discount.
    """
    if total < 0:
        raise ValueError("total cannot be negative")
    return 0.20 if total >= 5000 else 0.10 if total >= 1000 else 0.0


def main() -> None:
    """Print a short demo of every conditional form in this module."""
    print("Grade for 87:", grade(87))
    print("Sign of -5:", number_sign(-5))
    print("Age 16 is a:", age_group(16))
    print("2024 is a leap year:", is_leap_year(2024))
    print("Max of 3, 9, 5:", max_of_three(3, 9, 5))
    print("Ticket for age 10 (PKR):", ticket_price(10))
    print("Password 'python1234' strength:", password_strength("python1234"))
    print("Saturday is a:", day_type("Saturday"))
    print("Discount on 6000:", discount_rate(6000))


if __name__ == "__main__":
    main()
