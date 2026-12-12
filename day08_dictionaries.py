"""Day 8: Dictionaries.

Dictionaries store key -> value pairs, like a real dictionary maps a
word to its meaning. They are Python's go-to structure for looking
things up by name: a student's marks by subject, a product's price
by its code, word counts in a paragraph, and much more.

This module covers:
- Creating dictionaries and reading values safely with ``get``
- Adding, updating and removing keys (``update``, ``pop``,
  ``setdefault``)
- Looping over keys, values and items
- Merging dictionaries with ``|`` and building them from pairs
- Practical patterns: counting, grouping, inverting, top values

Run this file directly to see a short demo:

    python day08_dictionaries.py
"""

from __future__ import annotations


def get_or_default(record: dict, key: str, default: object = None) -> object:
    """Return ``record[key]`` if present, else *default* (no KeyError)."""
    return record.get(key, default)


def set_value(record: dict, key: str, value: object) -> dict:
    """Return a new dict with *key* set to *value* (input unchanged)."""
    return {**record, key: value}


def remove_key(record: dict, key: str) -> dict:
    """Return a new dict without *key*; missing keys are ignored."""
    result = dict(record)
    result.pop(key, None)
    return result


def merge(first: dict, second: dict) -> dict:
    """Return the two dicts merged; *second* wins on duplicate keys."""
    return first | second


def word_counts(text: str) -> dict[str, int]:
    """Count how often each word appears in *text* (case-insensitive)."""
    counts: dict[str, int] = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def group_by_first_letter(words: list[str]) -> dict[str, list[str]]:
    """Group words by their first letter, keeping the original order."""
    groups: dict[str, list[str]] = {}
    for word in words:
        if word:
            groups.setdefault(word[0].lower(), []).append(word)
    return groups


def invert(mapping: dict) -> dict:
    """Swap keys and values: {"a": 1} -> {1: "a"}.

    If two keys share a value, the later one wins.
    """
    return {value: key for key, value in mapping.items()}


def top_key(scores: dict[str, float]) -> str:
    """Return the key with the highest value (e.g. the top student).

    Raises:
        ValueError: if the dictionary is empty.
    """
    if not scores:
        raise ValueError("cannot take the top key of an empty dict")
    return max(scores, key=scores.get)


def total_values(numbers: dict[str, float]) -> float:
    """Return the sum of all values in the dictionary."""
    return sum(numbers.values())


def keys_sorted_by_value(scores: dict[str, float]) -> list[str]:
    """Return the keys ordered by value, highest first."""
    return sorted(scores, key=scores.get, reverse=True)


def nested_lookup(record: dict, *keys: str) -> object:
    """Walk nested dicts by *keys*; return None if any step is missing.

    Example: nested_lookup({"a": {"b": 5}}, "a", "b") -> 5
    """
    current: object = record
    for key in keys:
        if not isinstance(current, dict) or key not in current:
            return None
        current = current[key]
    return current


def main() -> None:
    """Print a short demo of every dictionary idea in this module."""
    marks = {"Maths": 92, "Physics": 85, "English": 88}
    print("Marks:", marks)
    print("Maths:", get_or_default(marks, "Maths"),
          "| Chemistry (missing):", get_or_default(marks, "Chemistry", 0))
    print("Add Chemistry:", set_value(marks, "Chemistry", 90))
    print("Remove Physics:", remove_key(marks, "Physics"))
    print("Merged:", merge(marks, {"Urdu": 95, "Maths": 94}))
    print("Total marks:", total_values(marks))
    print("Top subject:", top_key(marks))
    print("Subjects by marks:", keys_sorted_by_value(marks))

    print("Word counts:", word_counts("python is fun and python is easy"))
    print("Grouped:", group_by_first_letter(
        ["apple", "banana", "avocado", "berry"]))
    print("Inverted:", invert({"a": 1, "b": 2}))

    student = {"name": "Mohsin",
               "address": {"city": "Bahawalpur", "country": "Pakistan"}}
    print("City:", nested_lookup(student, "address", "city"))
    print("Missing path:", nested_lookup(student, "address", "zip"))


if __name__ == "__main__":
    main()
