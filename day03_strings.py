"""Day 3: Strings.

Python strings are immutable sequences of characters. This module
covers the everyday operations: indexing, slicing, concatenation,
f-strings, changing case, searching, splitting, joining, and
stripping whitespace -- plus a few handy helpers built on them.

Run this file directly to see a short demo:

    python day03_strings.py
"""

from __future__ import annotations


def greet(name: str) -> str:
    """Return a greeting built with an f-string."""
    return f"Hello, {name}!"


def reverse_string(text: str) -> str:
    """Return *text* reversed, using a slice with a step of -1."""
    return text[::-1]


def count_vowels(text: str) -> int:
    """Count the vowels (a, e, i, o, u) in *text*, case-insensitively."""
    vowels = set("aeiou")
    return sum(1 for char in text.lower() if char in vowels)


def is_palindrome(text: str) -> bool:
    """Return True when *text* reads the same forwards and backwards.

    Case and spaces are ignored, so "Race car" counts as a palindrome.
    """
    cleaned = "".join(char.lower() for char in text if char.isalnum())
    return cleaned == cleaned[::-1]


def count_words(text: str) -> int:
    """Return the number of words in *text* (split on any whitespace)."""
    return len(text.split())


def title_case(text: str) -> str:
    """Return *text* with each word capitalised, extra spaces tidied."""
    return " ".join(text.split()).title()


def initials(full_name: str) -> str:
    """Return the initials of *full_name*, e.g. "Muhammad Mohsin" -> "MM"."""
    parts = full_name.split()
    return "".join(part[0].upper() for part in parts if part)


def join_words(words: list[str], separator: str = " ") -> str:
    """Join *words* with *separator* (the ``str.join`` method)."""
    return separator.join(words)


def extract_username(email: str) -> str:
    """Return the part of *email* before the ``@`` sign.

    Raises:
        ValueError: if *email* does not contain exactly one ``@``.
    """
    if email.count("@") != 1:
        raise ValueError(f"not a valid email address: {email!r}")
    return email.split("@")[0]


def format_student(name: str, age: int, marks: float) -> str:
    """Return a one-line student summary using an f-string."""
    status = "passed" if marks >= 50 else "failed"
    return f"{name} (age {age}) scored {marks:.1f} and {status}."


def contains_word(text: str, word: str) -> bool:
    """Return True when *word* appears in *text* (case-insensitive)."""
    return word.lower() in text.lower()


def main() -> None:
    """Print a short demo of every idea in this module."""
    name = "  muhammad mohsin  "
    print(greet("Mohsin"))
    print("Cleaned name:", title_case(name))
    print("Initials:", initials("Muhammad Mohsin Nehan"))
    print("Reverse of 'Python':", reverse_string("Python"))
    print("Vowels in 'Hello World':", count_vowels("Hello World"))
    print("Is 'Race car' a palindrome?", is_palindrome("Race car"))
    print("Words in 'Python is fun':", count_words("Python is fun"))
    print("Joined:", join_words(["Python", "is", "fun"], " - "))
    print("Username of 'ali@example.com':", extract_username("ali@example.com"))
    print(format_student("Sara", 19, 87.5))
    print("'world' in 'Hello World'?", contains_word("Hello World", "world"))


if __name__ == "__main__":
    main()
