"""Day 20: Lambda and Built-in Functions.

A ``lambda`` is a small anonymous function written in one expression::

    square = lambda number: number * number

It is most useful when a short function is needed for a moment —
as the argument to another function such as ``sorted``, ``map`` or
``filter`` — rather than as a named function used all over a program.
For anything longer than one simple expression, a normal ``def``
function is clearer.

Covered here:
- lambda basics and lambdas returned from a factory function
- passing a lambda as an argument (``apply_operation``)
- ``map`` — apply a function to every item
- ``filter`` — keep only the items a test accepts
- ``zip`` — pair items from two (or more) sequences together,
  and unzipping pairs back apart
- ``sorted`` with a lambda ``key`` (by length, by score, ...)
- everyday built-ins: ``sum``, ``min``, ``max``, ``all``, ``any``,
  ``enumerate``
- ``functools.reduce`` for folding a sequence into one value

``map``, ``filter`` and ``zip`` are lazy: they produce values one at
a time, so the helpers below wrap them in ``list(...)`` when the
caller wants a finished list. None of the helpers change the lists
they are given.

Nothing runs at import time except the definitions below, so the
tests can import this file safely.
"""

from functools import reduce

__all__ = [
    "square",
    "make_multiplier",
    "make_multipliers",
    "apply_operation",
    "squares",
    "to_uppercase",
    "add_lists",
    "even_numbers",
    "long_words",
    "passing_students",
    "pair_names_and_scores",
    "zip_to_dict",
    "unzip_pairs",
    "sort_by_length",
    "sort_students_by_score",
    "total_and_average",
    "largest_and_smallest",
    "all_positive",
    "any_negative",
    "numbered_names",
    "product",
    "curved_passing_scores",
]

# A lambda assigned to a name works like a tiny function. This is
# shown for learning; in real code ``def square(...)`` is preferred
# when the function has a name and is reused.
square = lambda number: number * number  # noqa: E731


def make_multiplier(factor):
    """Return a lambda that multiplies its argument by ``factor``.

    The returned lambda remembers ``factor`` from the enclosing
    function — this is a closure, the same idea as Day 9.
    """
    return lambda number: number * factor


def make_multipliers(factors):
    """Return one multiplier lambda per factor, each keeping its own.

    The default argument ``factor=factor`` captures the value at the
    moment each lambda is created. Without it, every lambda would
    share the loop variable and all use the last factor — a classic
    Python pitfall.
    """
    return [lambda number, factor=factor: number * factor for factor in factors]


def apply_operation(first, second, operation):
    """Apply ``operation`` (any two-argument function) to the values.

    The caller decides the operation, often with a lambda::

        apply_operation(6, 3, lambda a, b: a - b)   # 3
    """
    return operation(first, second)


def squares(numbers):
    """Return the square of every number, using ``map``."""
    return list(map(lambda number: number * number, numbers))


def to_uppercase(words):
    """Return every word in capitals, using ``map``."""
    return list(map(lambda word: word.upper(), words))


def add_lists(first, second):
    """Add two lists item by item, using ``map`` with two iterables.

    ``map`` stops at the shorter list, just like ``zip`` does.
    """
    return list(map(lambda a, b: a + b, first, second))


def even_numbers(numbers):
    """Keep only the even numbers, using ``filter``."""
    return list(filter(lambda number: number % 2 == 0, numbers))


def long_words(words, min_length):
    """Keep only the words at least ``min_length`` characters long."""
    return list(filter(lambda word: len(word) >= min_length, words))


def passing_students(students, min_score=50):
    """Keep ``(name, score)`` pairs whose score reaches ``min_score``."""
    return list(filter(lambda student: student[1] >= min_score, students))


def pair_names_and_scores(names, scores):
    """Pair each name with its score using ``zip``.

    ``zip`` stops at the shorter sequence, so extra names or scores
    are simply left out.
    """
    return list(zip(names, scores))


def zip_to_dict(keys, values):
    """Build a dictionary by zipping keys together with values."""
    return dict(zip(keys, values))


def unzip_pairs(pairs):
    """Split a list of ``(first, second)`` pairs into two tuples.

    ``zip(*pairs)`` transposes the pairs; an empty list gives two
    empty tuples instead of an error.
    """
    if not pairs:
        return (), ()
    firsts, seconds = zip(*pairs)
    return firsts, seconds


def sort_by_length(words):
    """Return the words sorted shortest-first (a new list).

    The lambda ``key`` tells ``sorted`` what to compare: each word's
    length, not the word itself. Equal lengths keep their original
    order because Python's sort is stable.
    """
    return sorted(words, key=lambda word: len(word))


def sort_students_by_score(students):
    """Return ``(name, score)`` pairs sorted highest score first."""
    return sorted(students, key=lambda student: student[1], reverse=True)


def total_and_average(numbers):
    """Return ``(total, average)`` using ``sum`` and ``len``.

    Raises ``ValueError`` for an empty list, where an average would
    mean dividing by zero.
    """
    if not numbers:
        raise ValueError("numbers cannot be empty")
    total = sum(numbers)
    return total, total / len(numbers)


def largest_and_smallest(numbers):
    """Return ``(largest, smallest)`` using ``max`` and ``min``.

    Raises ``ValueError`` for an empty list.
    """
    if not numbers:
        raise ValueError("numbers cannot be empty")
    return max(numbers), min(numbers)


def all_positive(numbers):
    """Return True when every number is greater than zero (``all``)."""
    return all(number > 0 for number in numbers)


def any_negative(numbers):
    """Return True when at least one number is below zero (``any``)."""
    return any(number < 0 for number in numbers)


def numbered_names(names, start=1):
    """Pair each name with a position number using ``enumerate``."""
    return list(enumerate(names, start=start))


def product(numbers):
    """Multiply all the numbers together with ``functools.reduce``.

    ``reduce`` folds the sequence down one step at a time:
    ``((1 * a) * b) * c``. The starting value 1 means an empty list
    gives 1, the identity for multiplication.
    """
    return reduce(lambda running, number: running * number, numbers, 1)


def curved_passing_scores(scores, bonus=5, min_score=50):
    """Add ``bonus`` to each score, then keep the passing ones.

    This chains the day's tools together: ``map`` applies the curve
    and ``filter`` keeps the scores that now reach ``min_score``.
    """
    curved = map(lambda score: score + bonus, scores)
    return list(filter(lambda score: score >= min_score, curved))


def main():
    """Small demo of lambdas and the built-in functions."""
    print("square(7) =", square(7))

    triple = make_multiplier(3)
    print("triple(5) =", triple(5))
    print("apply_operation(6, 3, subtract) =",
          apply_operation(6, 3, lambda a, b: a - b))

    numbers = [1, 2, 3, 4, 5, 6]
    print("squares:", squares(numbers))
    print("evens:", even_numbers(numbers))
    print("add_lists:", add_lists([1, 2, 3], [10, 20, 30]))
    print("product:", product([2, 3, 4]))

    words = ["python", "is", "fun", "to", "learn"]
    print("uppercase:", to_uppercase(words))
    print("long words:", long_words(words, 4))
    print("by length:", sort_by_length(words))

    names = ["Ali", "Sara", "Bilal"]
    scores = [72, 91, 45]
    students = pair_names_and_scores(names, scores)
    print("students:", students)
    print("as dict:", zip_to_dict(names, scores))
    print("unzipped:", unzip_pairs(students))
    print("passing:", passing_students(students))
    print("by score:", sort_students_by_score(students))
    print("numbered:", numbered_names(names))
    print("curved passing:", curved_passing_scores(scores))

    print("total and average:", total_and_average(scores))
    print("largest and smallest:", largest_and_smallest(scores))
    print("all positive:", all_positive(scores))
    print("any negative:", any_negative(scores))


if __name__ == "__main__":
    main()
