"""Day 18: Generators.

A generator is a function that uses ``yield`` instead of ``return``.
Calling it does not run the body straight away; it returns a generator
object. Each ``next()`` call runs the body until the next ``yield``,
hands that value back, and pauses there, remembering local variables.

Generators are lazy: values are produced one at a time, only when
asked for. That makes them memory-friendly for large or even endless
sequences, because the whole sequence never has to exist at once.

Covered here:
- ``yield`` basics and stepping with ``next()``
- a counting generator and an endless counter
- Fibonacci numbers as a generator
- generator expressions, e.g. ``(x * x for x in range(5))``
- lazy filtering / mapping pipelines
- ``yield from`` to delegate to another iterable
- chunking an iterable into smaller pieces
- reading lines lazily (here from a list of lines, like a file)
- ``send()`` to pass a value back into a generator
- ``itertools.islice`` to take the first N items of an endless stream

Nothing runs at import time except the definitions below, so the tests
can import this file safely.
"""

from itertools import islice

__all__ = [
    "count_up_to",
    "count_forever",
    "fibonacci",
    "squares",
    "even_numbers",
    "take",
    "flatten",
    "chunked",
    "non_empty_lines",
    "running_total",
]


def count_up_to(limit):
    """Yield 1, 2, ..., ``limit`` one at a time.

    If ``limit`` is 0 or negative, the generator yields nothing.
    """
    number = 1
    while number <= limit:
        yield number
        number += 1


def count_forever(start=1):
    """Yield ``start``, ``start + 1``, ... forever.

    This never ends on its own, so the caller must stop taking values
    (for example with ``take`` below or ``itertools.islice``).
    """
    number = start
    while True:
        yield number
        number += 1


def fibonacci():
    """Yield Fibonacci numbers forever: 0, 1, 1, 2, 3, 5, 8, ...

    Only the last two values are kept in memory, no matter how many
    numbers have been produced.
    """
    current, next_value = 0, 1
    while True:
        yield current
        current, next_value = next_value, current + next_value


def squares(numbers):
    """Yield the square of each number, one at a time.

    Written with a generator expression to show the short form: the
    parentheses make it lazy, unlike ``[...]`` which builds a list.
    """
    yield from (number * number for number in numbers)


def even_numbers(numbers):
    """Yield only the even numbers from ``numbers``, lazily."""
    for number in numbers:
        if number % 2 == 0:
            yield number


def take(count, iterable):
    """Return a list of the first ``count`` items of ``iterable``.

    Handy for endless generators. If the iterable runs out first, the
    list is simply shorter. A negative ``count`` is a mistake.
    """
    if count < 0:
        raise ValueError("count cannot be negative")
    return list(islice(iterable, count))


def flatten(groups):
    """Yield every item of every group in order, using ``yield from``.

    ``yield from group`` is shorthand for yielding each item of
    ``group`` in a loop.
    """
    for group in groups:
        yield from group


def chunked(iterable, size):
    """Yield lists of at most ``size`` items from ``iterable``.

    The last chunk may be shorter. Works on generators too, because
    items are pulled one by one instead of slicing a list.
    """
    if size <= 0:
        raise ValueError("size must be positive")
    iterator = iter(iterable)
    while True:
        chunk = list(islice(iterator, size))
        if not chunk:
            return
        yield chunk


def non_empty_lines(lines):
    """Yield stripped, non-empty lines, one at a time.

    The same pattern works for an open file: iterating a file yields
    lines lazily instead of loading the whole file into memory.
    """
    for line in lines:
        cleaned = line.strip()
        if cleaned:
            yield cleaned


def running_total():
    """Keep a running total; values are sent in with ``send()``.

    Usage::

        totals = running_total()
        next(totals)        # prime it: returns 0
        totals.send(10)     # returns 10
        totals.send(5)      # returns 15

    The value passed to ``send()`` becomes the result of the
    ``yield`` expression inside the generator.
    """
    total = 0
    while True:
        received = yield total
        if received is not None:
            total += received


def main():
    """Small demo of each idea above."""
    print("count_up_to(5):", list(count_up_to(5)))

    counter = count_up_to(3)
    print("next() stepping:", next(counter), next(counter), next(counter))

    print("first 5 of count_forever(10):", take(5, count_forever(10)))
    print("first 8 Fibonacci numbers:", take(8, fibonacci()))
    print("squares of 1..5:", list(squares(range(1, 6))))
    print("evens up to 10:", list(even_numbers(range(1, 11))))

    # A lazy pipeline: nothing is computed until take() asks for it,
    # and only as many values as needed are ever produced.
    pipeline = squares(even_numbers(count_forever(1)))
    print("squares of first 4 evens:", take(4, pipeline))

    print("flatten:", list(flatten([[1, 2], [3], [4, 5, 6]])))
    print("chunked 1..7 by 3:", list(chunked(range(1, 8), 3)))
    print(
        "non-empty lines:",
        list(non_empty_lines(["  hello ", "", "  ", "world  "])),
    )

    totals = running_total()
    next(totals)  # prime the generator before sending
    print(
        "running totals:",
        totals.send(10),
        totals.send(5),
        totals.send(20),
    )


if __name__ == "__main__":
    main()
