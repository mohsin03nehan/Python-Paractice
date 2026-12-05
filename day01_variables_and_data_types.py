"""Day 1: Variables and Data Types.

A gentle introduction to Python's core built-in types:
``int``, ``float``, ``str``, ``bool``, ``list``, ``tuple``,
``dict`` and ``set`` -- how to create them, inspect them and
convert between them safely.

Run this file directly to see a short demo:

    python day01_variables_and_data_types.py
"""

from __future__ import annotations


def type_name(value: object) -> str:
    """Return the name of *value*'s type, e.g. ``"int"`` or ``"str"``."""
    return type(value).__name__


def describe(value: object) -> str:
    """Return a one-line description of *value* and its type."""
    return f"{value!r} is of type {type_name(value)}"


def is_whole_number(value: object) -> bool:
    """Return True only for real integers.

    ``bool`` is a subclass of ``int`` in Python, so booleans are
    explicitly excluded -- ``True`` is not treated as the number 1.
    """
    return isinstance(value, int) and not isinstance(value, bool)


def to_int(text: str) -> int:
    """Convert a string such as ``"42"`` to an int.

    Raises:
        ValueError: if the string is not a valid whole number.
    """
    cleaned = text.strip()
    try:
        return int(cleaned)
    except ValueError:
        raise ValueError(f"cannot convert {text!r} to an int") from None


def swap(first: object, second: object) -> tuple[object, object]:
    """Return the two values in reverse order (Python tuple swapping)."""
    return second, first


def unique_items(items: list) -> list:
    """Return *items* with duplicates removed, keeping the first order."""
    return list(dict.fromkeys(items))


def student_summary(name: str, age: int, marks: float) -> dict:
    """Build a small dictionary describing a student."""
    if age < 0:
        raise ValueError("age cannot be negative")
    return {
        "name": name,
        "age": age,
        "marks": marks,
        "passed": marks >= 50.0,
    }


def main() -> None:
    """Print a short demo of every idea in this module."""
    age = 21                # int
    height = 5.9            # float
    name = "Mohsin"         # str
    is_student = True       # bool
    skills = ["Python", "Git", "Python"]        # list (with a duplicate)
    point = (10, 20)                            # tuple (immutable)
    student = student_summary(name, age, 87.5)  # dict
    lucky_numbers = {7, 7, 42}                  # set (duplicates removed)

    for value in (age, height, name, is_student, skills, point, student):
        print(describe(value))

    print("Unique skills:", unique_items(skills))
    print("Lucky numbers:", sorted(lucky_numbers))
    print("Swapped point:", swap(point[0], point[1]))
    print("Age as text -> int:", to_int("21"))


if __name__ == "__main__":
    main()
