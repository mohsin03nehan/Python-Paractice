"""Day 19: Decorators.

A decorator is a function that takes another function and returns a
new function that adds some behaviour around it, without changing the
original function's own code.

Writing::

    @uppercase
    def greet(name):
        return f"hello, {name}"

is exactly the same as writing ``greet = uppercase(greet)`` after the
definition. The ``@`` line is just convenient syntax.

Covered here:
- a simple decorator with no arguments (``uppercase``)
- ``functools.wraps`` so the wrapped function keeps its name and
  docstring instead of looking like the inner ``wrapper``
- decorators that accept arguments, e.g. ``@repeat(3)`` — these need
  one extra level of nesting (a decorator factory)
- stacking two decorators on one function
- stateful decorators: counting calls and memoising (caching) results
- a validation decorator that checks arguments before the call
- a timing decorator that records how long the last call took

Nothing runs at import time except the definitions below, so the tests
can import this file safely.
"""

import time
from functools import wraps

__all__ = [
    "uppercase",
    "repeat",
    "add_prefix",
    "count_calls",
    "memoize",
    "require_non_negative",
    "measure_time",
    "greet",
    "greet_loudly_twice",
    "add",
    "fibonacci",
    "square_root_area",
]


def uppercase(func):
    """Decorator: return the wrapped function's text result in capitals.

    The original function still returns normal text; only the value
    handed back to the caller is upper-cased.
    """

    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result.upper()

    return wrapper


def repeat(times):
    """Decorator factory: run the function ``times`` times.

    ``repeat`` itself is not the decorator — calling ``repeat(3)``
    returns the decorator, which then wraps the function. The wrapped
    function returns a list with one result per run, so the caller can
    see every run instead of only the last one.

    ``times`` must be at least 1.
    """
    if times < 1:
        raise ValueError("times must be at least 1")

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            return [func(*args, **kwargs) for _ in range(times)]

        return wrapper

    return decorator


def add_prefix(prefix):
    """Decorator factory: put ``prefix`` in front of a text result."""

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            return prefix + func(*args, **kwargs)

        return wrapper

    return decorator


def count_calls(func):
    """Decorator: count how many times the function has been called.

    The count lives on the wrapper itself as ``wrapper.calls``, so it
    can be read (and reset) from outside: ``add.calls``.
    """

    @wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)

    wrapper.calls = 0
    return wrapper


def memoize(func):
    """Decorator: remember results so repeat calls skip the work.

    The first call with a given set of arguments runs the function and
    stores the result in a dictionary; later calls with the same
    arguments return the stored value. This turns the exponential
    recursive Fibonacci below into a fast one. Arguments must be
    hashable (numbers, strings, tuples — not lists).
    """
    cache = {}

    @wraps(func)
    def wrapper(*args, **kwargs):
        key = (args, tuple(sorted(kwargs.items())))
        if key not in cache:
            cache[key] = func(*args, **kwargs)
        return cache[key]

    wrapper.cache = cache
    return wrapper


def require_non_negative(func):
    """Decorator: reject negative numeric arguments before calling.

    Every positional and keyword argument that is a number must be
    zero or greater, otherwise ``ValueError`` is raised and the
    wrapped function never runs. Non-numeric arguments are ignored.
    """

    @wraps(func)
    def wrapper(*args, **kwargs):
        for value in list(args) + list(kwargs.values()):
            if isinstance(value, (int, float)) and value < 0:
                raise ValueError("arguments must be non-negative")
        return func(*args, **kwargs)

    return wrapper


def measure_time(func):
    """Decorator: record how long the most recent call took.

    The result is returned unchanged; the elapsed seconds are stored
    on ``wrapper.last_elapsed`` (``None`` until the first call).
    """

    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            wrapper.last_elapsed = time.perf_counter() - start

    wrapper.last_elapsed = None
    return wrapper


@uppercase
def greet(name):
    """Return a greeting for ``name`` (upper-cased by the decorator)."""
    return f"hello, {name}"


# Stacking: decorators apply bottom-up, so ``uppercase`` wraps the
# function first and ``repeat`` then runs that wrapped version twice.
@repeat(2)
@uppercase
def greet_loudly_twice(name):
    """Return the loud greeting twice, as a list."""
    return f"hello, {name}"


@count_calls
def add(first, second):
    """Return the sum of two numbers (calls are counted)."""
    return first + second


@memoize
def fibonacci(number):
    """Return the ``number``-th Fibonacci number, using a cache.

    Without memoising, this recursion repeats the same smaller calls
    over and over. With the cache, each value is computed only once.
    """
    if number < 0:
        raise ValueError("number cannot be negative")
    if number < 2:
        return number
    return fibonacci(number - 1) + fibonacci(number - 2)


@require_non_negative
def square_root_area(side):
    """Return the area of a square; ``side`` must not be negative."""
    return side * side


def main():
    """Small demo of each decorator."""
    print(greet("Mohsin"))
    print(greet_loudly_twice("Mohsin"))
    print("greet keeps its name:", greet.__name__)

    print("add(2, 3) =", add(2, 3))
    print("add(10, 5) =", add(10, 5))
    print("add was called", add.calls, "times")

    print("fibonacci(20) =", fibonacci(20))
    print("cached Fibonacci values:", len(fibonacci.cache))

    print("square_root_area(4) =", square_root_area(4))
    try:
        square_root_area(-4)
    except ValueError as error:
        print("rejected:", error)

    # measure_time is outermost here, so last_elapsed is readable
    # directly on slow_sum after the call.
    @measure_time
    @add_prefix("Result: ")
    def slow_sum(limit):
        """Add the numbers from 1 to ``limit``."""
        return str(sum(range(1, limit + 1)))

    print(slow_sum(100))
    print("last call took", round(slow_sum.last_elapsed, 6), "seconds")


if __name__ == "__main__":
    main()
