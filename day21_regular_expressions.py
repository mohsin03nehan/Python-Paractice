"""Day 21: Regular Expressions.

A regular expression (regex) is a pattern that describes text to
find, check or replace. Python's standard-library ``re`` module
provides them::

    import re
    re.findall(r"\\d+", "Room 12, floor 3")   # ['12', '3']

Useful building blocks:
- ``\\d`` a digit, ``\\w`` a word character (letter, digit, ``_``),
  ``\\s`` whitespace; capitals (``\\D``, ``\\W``, ``\\S``) mean "not"
- ``.`` any character except a newline
- ``*`` zero or more, ``+`` one or more, ``?`` zero or one,
  ``{n,m}`` between n and m times
- ``[abc]`` one character from a set, ``[^abc]`` one outside it
- ``^`` start of the string, ``$`` end of the string
- ``(...)`` a capturing group, ``(?P<name>...)`` a named group
- ``|`` alternation — match this or that

Always write patterns as raw strings (``r"\\d+"``) so backslashes
reach the regex engine unchanged.

The main ``re`` functions:
- ``re.search``  — first match anywhere in the text (or ``None``)
- ``re.match``   — match only at the very start of the text
- ``re.fullmatch`` — the whole string must match (best for checks)
- ``re.findall`` — every match, as a list
- ``re.sub``     — replace every match
- ``re.split``   — split the text where the pattern matches

A pattern used more than once can be compiled once with
``re.compile`` and reused, as ``WORD_PATTERN`` below shows.

Regexes are great for finding shapes in text (numbers, hashtags,
dates). For fully validating something complex like every legal
email address they get unwieldy, so the email check here is a
practical everyday pattern, not the complete official standard.

Nothing runs at import time except the definitions below, so the
tests can import this file safely.
"""

import re

__all__ = [
    "WORD_PATTERN",
    "is_valid_email",
    "extract_emails",
    "is_valid_username",
    "is_valid_pin",
    "is_valid_hex_color",
    "extract_numbers",
    "extract_integers",
    "first_number",
    "starts_with_number",
    "extract_hashtags",
    "extract_mentions",
    "extract_quoted_text",
    "parse_date",
    "find_words_starting_with",
    "count_word_occurrences",
    "mask_digits",
    "collapse_whitespace",
    "split_words",
    "double_numbers",
    "swap_first_and_last_name",
]

# Compiled once, reused by split_words: one or more word characters.
WORD_PATTERN = re.compile(r"\w+")

# Practical everyday email shape: something@something.something,
# with no spaces. Deliberately simpler than the full standard.
_EMAIL_PATTERN = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")


def is_valid_email(text):
    """Return True when ``text`` looks like an email address.

    ``fullmatch`` requires the pattern to cover the whole string,
    so trailing junk such as ``"a@b.com extra"`` is rejected.
    """
    return _EMAIL_PATTERN.fullmatch(text) is not None


def extract_emails(text):
    """Return every email-shaped substring found in ``text``."""
    return [match.group() for match in _EMAIL_PATTERN.finditer(text)]


def is_valid_username(text):
    """Return True for 3-15 letters, digits or underscores.

    The ``{3,15}`` quantifier limits the length, and ``\\w`` covers
    letters, digits and the underscore.
    """
    return re.fullmatch(r"\w{3,15}", text) is not None


def is_valid_pin(text):
    """Return True when ``text`` is exactly four digits."""
    return re.fullmatch(r"\d{4}", text) is not None


def is_valid_hex_color(text):
    """Return True for a CSS hex colour like ``#4F46E5`` or ``#FFF``.

    ``(?:...)`` is a non-capturing group, and ``|`` offers the
    choice of six hex digits or three. ``re.IGNORECASE`` allows
    lower-case hex letters too.
    """
    pattern = r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})"
    return re.fullmatch(pattern, text) is not None


def extract_numbers(text):
    """Return every number in ``text`` as a float.

    The pattern matches whole numbers and decimals such as ``42``
    and ``3.14``. A trailing dot with no digits (``"5."``) gives
    just ``5.0``.
    """
    return [float(value) for value in re.findall(r"\d+(?:\.\d+)?", text)]


def extract_integers(text):
    """Return every whole number in ``text`` as an int.

    Lookarounds keep decimals out: ``(?<!\\d\\.)`` rejects the ``14``
    in ``3.14`` (preceded by a digit and a dot) and ``(?!\\.\\d)``
    rejects the ``3`` (followed by a dot and a digit), while a
    sentence-ending ``"room 12."`` still counts.
    """
    pattern = r"(?<!\d)(?<!\d\.)\d+(?!\d)(?!\.\d)"
    return [int(value) for value in re.findall(pattern, text)]


def first_number(text):
    """Return the first whole number in ``text`` as an int, or None.

    ``re.search`` scans the whole string, unlike ``re.match``.
    """
    match = re.search(r"\d+", text)
    return int(match.group()) if match else None


def starts_with_number(text):
    """Return True when ``text`` begins with a digit.

    ``re.match`` only tries at the start of the string, which is
    exactly what this check needs.
    """
    return re.match(r"\d", text) is not None


def extract_hashtags(text):
    """Return hashtags such as ``#python`` found in ``text``."""
    return re.findall(r"#\w+", text)


def extract_mentions(text):
    """Return @mentions such as ``@mohsin`` found in ``text``.

    The lookbehind ``(?<!\\w)`` stops the ``@`` inside an email
    address from counting as a mention.
    """
    return re.findall(r"(?<!\w)@\w+", text)


def extract_quoted_text(text):
    """Return the contents of every double-quoted part of ``text``.

    ``[^"]*`` means "any characters except a quote", so each match
    stops at its closing quote. The capturing group returns only
    the text inside the quotes.
    """
    return re.findall(r'"([^"]*)"', text)


def parse_date(text):
    """Parse a ``DD-MM-YYYY`` date into a dict, or return None.

    Named groups ``(?P<day>...)`` let each part be read by name
    from ``match.groupdict()``. Only the shape is checked here;
    whether the date exists on a calendar is a job for ``datetime``
    (a later day).
    """
    match = re.fullmatch(
        r"(?P<day>\d{2})-(?P<month>\d{2})-(?P<year>\d{4})", text
    )
    if match is None:
        return None
    return {name: int(value) for name, value in match.groupdict().items()}


def find_words_starting_with(text, letter):
    """Return words in ``text`` that start with ``letter``.

    Matching is case-insensitive, and ``\\b`` makes sure the letter
    is at the start of a word, not in the middle of one.
    """
    if len(letter) != 1 or not letter.isalpha():
        raise ValueError("letter must be a single alphabetic character")
    pattern = rf"\b{re.escape(letter)}\w*"
    return re.findall(pattern, text, flags=re.IGNORECASE)


def count_word_occurrences(text, word):
    """Count whole-word, case-insensitive occurrences of ``word``.

    ``re.escape`` treats the word literally, so a word containing
    regex characters such as ``c++`` is searched for as-is. The
    lookarounds ``(?<!\\w)`` and ``(?!\\w)`` require non-word
    characters (or the string ends) on both sides, which stops
    ``cat`` matching inside ``cats`` and also works for ``c++``,
    where a plain ``\\b`` after the ``+`` would fail.
    """
    if not word:
        raise ValueError("word cannot be empty")
    pattern = rf"(?<!\w){re.escape(word)}(?!\w)"
    return len(re.findall(pattern, text, flags=re.IGNORECASE))


def mask_digits(text, mask="*"):
    """Replace every digit in ``text`` with ``mask`` using ``re.sub``."""
    return re.sub(r"\d", mask, text)


def collapse_whitespace(text):
    """Squeeze runs of whitespace down to single spaces and trim ends."""
    return re.sub(r"\s+", " ", text).strip()


def split_words(text):
    """Split ``text`` into words, dropping punctuation.

    Uses the compiled ``WORD_PATTERN`` with ``findall``; this is
    often cleaner than ``re.split`` when separators vary.
    """
    return WORD_PATTERN.findall(text)


def double_numbers(text):
    """Double every whole number appearing in ``text``.

    ``re.sub`` accepts a function: it receives each match and
    returns the replacement string, so the new value can be
    computed instead of fixed.
    """
    return re.sub(r"\d+", lambda match: str(int(match.group()) * 2), text)


def swap_first_and_last_name(name):
    """Turn ``"First Last"`` into ``"Last, First"``.

    The replacement string refers back to the captured groups with
    ``\\2`` and ``\\1``. Names that are not exactly two words are
    returned unchanged.
    """
    return re.sub(r"^(\w+) (\w+)$", r"\2, \1", name)


def main():
    """Small demo of regular expressions."""
    print("valid email:", is_valid_email("mohsin@example.com"))
    print("valid email:", is_valid_email("not-an-email"))
    print("emails:", extract_emails("Mail ali@test.com or sara@site.org"))
    print("username ok:", is_valid_username("mohsin_03"))
    print("pin ok:", is_valid_pin("1234"), is_valid_pin("12345"))
    print("hex colour ok:", is_valid_hex_color("#4F46E5"))

    text = "Room 12 costs 1500.50, floor 3 has 8 chairs"
    print("numbers:", extract_numbers(text))
    print("integers:", extract_integers(text))
    print("first number:", first_number(text))
    print("starts with number:", starts_with_number("3 chairs"))

    post = "Learning #python and #regex with @mohsin today"
    print("hashtags:", extract_hashtags(post))
    print("mentions:", extract_mentions(post))
    print("quoted:", extract_quoted_text('She said "keep going" twice'))
    print("date:", parse_date("25-12-2026"))
    print("p-words:", find_words_starting_with("Python is pure fun", "p"))
    print("cat count:", count_word_occurrences("Cat, cats and CAT", "cat"))

    print("masked:", mask_digits("Card 1234 5678"))
    print("collapsed:", collapse_whitespace("  too   many\t spaces  "))
    print("words:", split_words("Hello, world! Python... is fun."))
    print("doubled:", double_numbers("Buy 3 apples and 12 oranges"))
    print("swapped:", swap_first_and_last_name("Muhammad Mohsin"))


if __name__ == "__main__":
    main()
