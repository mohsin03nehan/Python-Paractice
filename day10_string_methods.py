"""Day 10: String Methods.

Strings come with built-in methods for cleaning, checking and
reshaping text. Strings are immutable, so every method returns a
*new* string and leaves the original untouched. This module covers
the methods used most often in real programs:

- Cleaning whitespace: ``strip``, ``lstrip``, ``rstrip``
- Changing case: ``lower``, ``upper``, ``title``, ``capitalize``,
  ``swapcase``
- Checking content: ``startswith``, ``endswith``, ``isdigit``,
  ``isalpha``, ``isalnum``, ``isspace``
- Searching: ``find`` and ``count``
- Replacing: ``replace``, ``removeprefix``, ``removesuffix``
- Splitting and joining: ``split``, ``splitlines``, ``join``,
  ``partition``
- Padding and alignment: ``center``, ``ljust``, ``rjust``, ``zfill``

Run this file directly to see a short demo:

    python day10_string_methods.py
"""

from __future__ import annotations


def clean_text(text: str) -> str:
    """Trim the ends and collapse runs of whitespace to one space.

    ``split()`` with no argument splits on any whitespace and drops
    empty pieces, so joining the pieces back gives tidy text.
    """
    return " ".join(text.split())


def normalize_name(name: str) -> str:
    """Return a name cleaned up and in title case."""
    return clean_text(name).title()


def case_variants(text: str) -> dict[str, str]:
    """Return the common case versions of *text* in a dictionary."""
    return {
        "lower": text.lower(),
        "upper": text.upper(),
        "title": text.title(),
        "capitalized": text.capitalize(),
        "swapped": text.swapcase(),
    }


def starts_and_ends(text: str, prefix: str, suffix: str) -> bool:
    """Return True if *text* starts with *prefix* and ends with *suffix*."""
    return text.startswith(prefix) and text.endswith(suffix)


def find_word(text: str, word: str) -> int:
    """Return the index where *word* first appears, or -1 if absent.

    ``find`` returns -1 instead of raising, unlike ``index``.
    """
    return text.find(word)


def count_occurrences(text: str, piece: str) -> int:
    """Return how many times *piece* appears in *text*."""
    return text.count(piece)


def replace_word(text: str, old: str, new: str) -> str:
    """Return *text* with every occurrence of *old* replaced by *new*."""
    return text.replace(old, new)


def strip_affixes(text: str, prefix: str = "", suffix: str = "") -> str:
    """Remove *prefix* and/or *suffix* only when they are present."""
    return text.removeprefix(prefix).removesuffix(suffix)


def split_words(text: str) -> list[str]:
    """Split *text* into words on whitespace."""
    return text.split()


def split_lines(text: str) -> list[str]:
    """Split *text* into lines, whatever line ending it uses."""
    return text.splitlines()


def join_words(words: list[str], separator: str = " ") -> str:
    """Join *words* into one string with *separator* between them."""
    return separator.join(words)


def split_once(text: str, separator: str) -> tuple[str, str, str]:
    """Split at the first *separator*: (before, separator, after).

    ``partition`` always returns three parts; when the separator is
    missing, the last two parts are empty strings.
    """
    return text.partition(separator)


def classify_text(text: str) -> dict[str, bool]:
    """Report what kind of characters *text* is made of.

    The ``is...`` methods return False for an empty string.
    """
    return {
        "is_alpha": text.isalpha(),
        "is_digit": text.isdigit(),
        "is_alnum": text.isalnum(),
        "is_space": text.isspace(),
    }


def align_text(text: str, width: int, align: str = "center") -> str:
    """Pad *text* to *width*: align is 'left', 'right' or 'center'.

    Raises:
        ValueError: if *align* is not one of those three words.
    """
    if align == "left":
        return text.ljust(width)
    if align == "right":
        return text.rjust(width)
    if align == "center":
        return text.center(width)
    raise ValueError("align must be 'left', 'right' or 'center'")


def pad_number(number: int, width: int) -> str:
    """Return *number* as text padded with leading zeros to *width*."""
    return str(number).zfill(width)


def slugify(title: str) -> str:
    """Turn a title into a URL-style slug: 'My First Post' -> 'my-first-post'."""
    return "-".join(title.lower().split())


def main() -> None:
    """Print a short demo of every string method in this module."""
    messy = "   muhammad   mohsin   nehan  "
    print("Cleaned:", repr(clean_text(messy)))
    print("Name:", normalize_name(messy))
    print("Cases:", case_variants("Python is Fun"))
    print("File check:", starts_and_ends("report.pdf", "report", ".pdf"))
    print("Find 'Python':", find_word("I love Python programming", "Python"))
    print("Count of 'a':", count_occurrences("banana", "a"))
    print("Replace:", replace_word("I like Java", "Java", "Python"))
    print("Strip affixes:", strip_affixes("www.example.com", "www.", ".com"))
    print("Words:", split_words("one two three"))
    print("Lines:", split_lines("first\nsecond\nthird"))
    print("Joined:", join_words(["Python", "is", "fun"], separator="-"))
    print("Partition:", split_once("name=Mohsin", "="))
    print("Classify 'abc123':", classify_text("abc123"))
    print("Aligned:", repr(align_text("hi", 8)), repr(align_text("hi", 8, "left")))
    print("Padded number:", pad_number(7, 4))
    print("Slug:", slugify("My First Python Post"))


if __name__ == "__main__":
    main()
