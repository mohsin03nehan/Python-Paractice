"""Day 7: Tuples and Sets.

Tuples are ordered collections that cannot be changed after creation
(immutable) -- good for fixed data like coordinates or a student's
record. Sets are unordered collections of unique items -- good for
removing duplicates and for set maths like union and intersection.

This module covers:
- Tuple packing/unpacking, indexing, slicing, count and index
- Named tuples (tuples with readable field names)
- Set creation, add/discard, membership tests
- Union, intersection, difference and symmetric difference
- Subset/superset checks and frozenset (an immutable set)

Run this file directly to see a short demo:

    python day07_tuples_and_sets.py
"""

from __future__ import annotations

from collections import namedtuple

# A named tuple is a tuple whose fields also have names, so
# student.name reads better than student[0].
Student = namedtuple("Student", ["name", "roll_no", "semester"])


def swap(first: object, second: object) -> tuple:
    """Return the two values swapped, using tuple unpacking."""
    first, second = second, first
    return first, second


def min_max(numbers: list[float]) -> tuple[float, float]:
    """Return (smallest, largest) as a tuple.

    Raises:
        ValueError: if the list is empty.
    """
    if not numbers:
        raise ValueError("cannot take min/max of an empty list")
    return min(numbers), max(numbers)


def tuple_with_item(items: tuple, item: object) -> tuple:
    """Return a NEW tuple with *item* added at the end.

    Tuples cannot be changed, so "adding" always makes a new tuple.
    """
    return items + (item,)


def count_in_tuple(items: tuple, item: object) -> int:
    """Return how many times *item* appears in the tuple."""
    return items.count(item)


def unique_items(items: list) -> list:
    """Return the items with duplicates removed, keeping first order."""
    seen: set = set()
    result: list = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


def common_items(first: list, second: list) -> set:
    """Return the set of items present in both lists (intersection)."""
    return set(first) & set(second)


def only_in_first(first: list, second: list) -> set:
    """Return the set of items in *first* but not in *second*."""
    return set(first) - set(second)


def in_either(first: list, second: list) -> set:
    """Return the set of items in either list (union)."""
    return set(first) | set(second)


def in_exactly_one(first: list, second: list) -> set:
    """Return items in exactly one of the lists (symmetric difference)."""
    return set(first) ^ set(second)


def is_subset(smaller: list, bigger: list) -> bool:
    """Return True if every item of *smaller* is also in *bigger*."""
    return set(smaller) <= set(bigger)


def add_and_discard(items: set, to_add: object, to_discard: object) -> set:
    """Return a new set with one item added and one discarded.

    ``discard`` is used instead of ``remove`` because discard does
    not raise an error when the item is missing. The input set is
    not changed.
    """
    result = set(items)
    result.add(to_add)
    result.discard(to_discard)
    return result


def letters_in(text: str) -> set:
    """Return the set of distinct letters in *text* (spaces ignored)."""
    return {character for character in text.lower() if character.isalpha()}


def main() -> None:
    """Print a short demo of every tuple and set idea in this module."""
    point = (3, 4)  # a tuple: fixed coordinates
    print("Point:", point, "| x:", point[0], "| y:", point[1])
    print("Swap (1, 2):", swap(1, 2))
    print("Min/max of marks:", min_max([78, 92, 65, 92, 88]))
    print("Tuple with item added:", tuple_with_item((1, 2, 3), 4))
    print("92 appears", count_in_tuple((78, 92, 65, 92), 92), "times")

    student = Student(name="Mohsin", roll_no="SE-2023-001", semester=7)
    print("Student:", student.name, "| semester:", student.semester)

    morning = ["Ali", "Sara", "Ali", "Usman", "Sara"]
    evening = ["Sara", "Fatima", "Usman"]
    print("Unique (morning):", unique_items(morning))
    print("In both shifts:", sorted(common_items(morning, evening)))
    print("Only morning:", sorted(only_in_first(morning, evening)))
    print("In either shift:", sorted(in_either(morning, evening)))
    print("In exactly one:", sorted(in_exactly_one(morning, evening)))
    print("Sara+Usman subset of morning:",
          is_subset(["Sara", "Usman"], morning))
    print("Add Bilal, discard Ali:",
          sorted(add_and_discard(set(morning), "Bilal", "Ali")))
    print("Letters in 'Python':", sorted(letters_in("Python")))


if __name__ == "__main__":
    main()
