"""Day 6: Lists.

Lists are ordered, changeable collections. This module practises:

- Creating lists, indexing (including negative indexes) and slicing
- Changing a list: ``append``, ``extend``, ``insert``, ``remove``, ``pop``
- Searching: ``in``, ``index``, ``count``
- Sorting and reversing: ``sort`` / ``sorted``, ``reverse`` / ``reversed``
- Copying: why ``new = old`` shares one list, and how ``copy()`` fixes it
- List methods in real tasks: removing duplicates, flattening, chunking

Run this file directly to see a short demo:

    python day06_lists.py
"""

from __future__ import annotations


def get_or_default(numbers: list[int], index: int, default: int = 0) -> int:
    """Return ``numbers[index]`` (negative indexes work), or *default*.

    Out-of-range indexes return the default instead of raising IndexError.
    """
    if -len(numbers) <= index < len(numbers):
        return numbers[index]
    return default


def add_and_remove(numbers: list[int], value_to_add: int, value_to_remove: int) -> list[int]:
    """Return a new list with *value_to_add* appended and *value_to_remove* removed.

    The input list is not changed. If the value to remove is missing,
    only the append happens.
    """
    result = numbers.copy()
    result.append(value_to_add)
    if value_to_remove in result:
        result.remove(value_to_remove)
    return result


def insert_sorted(numbers: list[int], value: int) -> list[int]:
    """Insert *value* into a sorted list and keep it sorted.

    The input list is not changed; a new sorted list is returned.
    """
    result = numbers.copy()
    result.append(value)
    result.sort()
    return result


def remove_duplicates(values: list[int]) -> list[int]:
    """Return the values with duplicates removed, keeping the first order."""
    seen: list[int] = []
    for value in values:
        if value not in seen:
            seen.append(value)
    return seen


def second_largest(numbers: list[int]) -> int:
    """Return the second largest distinct number in the list.

    Raises:
        ValueError: if fewer than two distinct numbers are present.
    """
    unique = sorted(set(numbers), reverse=True)
    if len(unique) < 2:
        raise ValueError("need at least two distinct numbers")
    return unique[1]


def flatten(nested: list[list[int]]) -> list[int]:
    """Flatten one level of nesting, e.g. [[1, 2], [3]] -> [1, 2, 3]."""
    flat: list[int] = []
    for group in nested:
        flat.extend(group)
    return flat


def chunk(values: list[int], size: int) -> list[list[int]]:
    """Split *values* into chunks of *size* (the last chunk may be shorter).

    Raises:
        ValueError: if size is smaller than 1.
    """
    if size < 1:
        raise ValueError("chunk size must be at least 1")
    return [values[i:i + size] for i in range(0, len(values), size)]


def count_occurrences(values: list[int], target: int) -> int:
    """Return how many times *target* appears in *values*."""
    return values.count(target)


def find_all_positions(values: list[int], target: int) -> list[int]:
    """Return every index where *target* appears in *values*."""
    return [index for index, value in enumerate(values) if value == target]


def rotate(numbers: list[int], steps: int) -> list[int]:
    """Return the list rotated to the right by *steps* places.

    Rotating by the list's own length (or a multiple of it) returns
    the list unchanged. The input list is not changed.
    """
    if not numbers:
        return []
    steps = steps % len(numbers)
    return numbers[-steps:] + numbers[:-steps] if steps else numbers.copy()


def merge_sorted(first: list[int], second: list[int]) -> list[int]:
    """Merge two sorted lists into one sorted list (without sorting again)."""
    merged: list[int] = []
    i = j = 0
    while i < len(first) and j < len(second):
        if first[i] <= second[j]:
            merged.append(first[i])
            i += 1
        else:
            merged.append(second[j])
            j += 1
    merged.extend(first[i:])
    merged.extend(second[j:])
    return merged


def filter_evens(numbers: list[int]) -> list[int]:
    """Return only the even numbers, keeping their original order."""
    return [number for number in numbers if number % 2 == 0]


def sorted_by_length(words: list[str]) -> list[str]:
    """Return the words sorted by length, shortest first.

    Words of equal length keep their original order (stable sort).
    """
    return sorted(words, key=len)


def safe_copy_demo() -> tuple[list[int], list[int]]:
    """Show why copying matters: return (original, changed copy).

    The copy gets an extra item, but the original stays untouched.
    """
    original = [1, 2, 3]
    copied = original.copy()
    copied.append(4)
    return original, copied


def main() -> None:
    """Print a short demo of every list operation in this module."""
    scores = [88, 72, 95, 72, 61]
    print("Scores:", scores)
    print("First / last:", get_or_default(scores, 0), get_or_default(scores, -1))
    print("Out of range:", get_or_default(scores, 10, -1))
    print("Add 80, remove 61:", add_and_remove(scores, 80, 61))
    print("Insert 25 into [10, 20, 30]:", insert_sorted([10, 20, 30], 25))
    print("No duplicates:", remove_duplicates([1, 2, 2, 3, 1, 4]))
    print("Second largest:", second_largest(scores))
    print("Flattened:", flatten([[1, 2], [3], [4, 5]]))
    print("Chunks of 3:", chunk([1, 2, 3, 4, 5, 6, 7], 3))
    print("72 appears:", count_occurrences(scores, 72), "times")
    print("Positions of 72:", find_all_positions(scores, 72))
    print("Rotated by 2:", rotate([1, 2, 3, 4, 5], 2))
    print("Merged:", merge_sorted([1, 3, 5], [2, 4, 6]))
    print("Evens only:", filter_evens([1, 2, 3, 4, 5, 6]))
    print("By length:", sorted_by_length(["banana", "fig", "apple", "kiwi"]))
    original, copied = safe_copy_demo()
    print("Original after copy changed:", original, "| copy:", copied)


if __name__ == "__main__":
    main()
