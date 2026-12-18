"""Day 14: Modules and Imports.

A module is just a Python file whose functions, classes and variables
can be reused in other files with ``import``. Python ships with a large
standard library of ready-made modules, so common jobs (maths,
statistics, paths, ...) rarely need to be written from scratch.

Covered here:
- ``import math`` — use the whole module as ``math.pi``, ``math.hypot``
- ``from math import sqrt`` — import one name directly
- ``import math as m`` — give a module a shorter alias
- ``import statistics`` / ``import os`` / ``import sys`` — more
  standard-library modules
- ``importlib.import_module`` — load a module by its name at runtime
- ``dir(module)`` — list the names a module provides
- ``__name__`` and the ``if __name__ == "__main__"`` guard, which keeps
  demo code from running when the file is only imported
- ``__all__`` — declare the public names of this module

Nothing runs at import time except the definitions below, so the tests
can import this file safely.
"""

import math
import os
import statistics
import sys
from importlib import import_module
from math import sqrt

import math as m  # alias style: the same module under a shorter name

__all__ = [
    "circle_area",
    "hypotenuse",
    "square_root",
    "factorial_value",
    "greatest_common_divisor",
    "average",
    "join_path_parts",
    "python_version",
    "module_name",
    "is_main_module",
    "public_names",
    "load_module",
    "module_attribute",
]


def circle_area(radius):
    """Return the area of a circle, using ``math.pi`` from the module."""
    if radius < 0:
        raise ValueError("radius cannot be negative")
    return math.pi * radius ** 2


def hypotenuse(side_a, side_b):
    """Return the hypotenuse of a right triangle via ``math.hypot``."""
    return math.hypot(side_a, side_b)


def square_root(number):
    """Return the square root, using the directly imported ``sqrt``."""
    if number < 0:
        raise ValueError("cannot take the square root of a negative number")
    return sqrt(number)


def factorial_value(number):
    """Return ``number!`` using the aliased module ``m`` (``math``)."""
    if number < 0:
        raise ValueError("factorial is not defined for negative numbers")
    return m.factorial(number)


def greatest_common_divisor(first, second):
    """Return the greatest common divisor of two integers."""
    return math.gcd(first, second)


def average(numbers):
    """Return the mean of ``numbers`` using the ``statistics`` module."""
    if not numbers:
        raise ValueError("cannot average an empty list")
    return statistics.mean(numbers)


def join_path_parts(*parts):
    """Join path pieces with ``os.path.join`` (correct separator per OS)."""
    return os.path.join(*parts)


def python_version():
    """Return the running Python version as a ``(major, minor)`` tuple."""
    return (sys.version_info.major, sys.version_info.minor)


def module_name():
    """Return this module's ``__name__``.

    It is ``"__main__"`` when the file is run directly, and the module
    name (``"day14_modules_and_imports"``) when another file imports it.
    """
    return __name__


def is_main_module(name=None):
    """Return True if ``name`` (default: this module) is run as a script."""
    if name is None:
        name = __name__
    return name == "__main__"


def public_names(module=None):
    """Return the sorted public names of ``module`` (default: this one).

    Public means the name does not start with an underscore; ``dir()``
    is what lists everything a module provides.
    """
    if module is None:
        module = sys.modules[__name__]
    return sorted(name for name in dir(module) if not name.startswith("_"))


def load_module(name):
    """Load and return the module called ``name`` at runtime.

    Raises ``ModuleNotFoundError`` if no such module exists.
    """
    return import_module(name)


def module_attribute(module_name_to_load, attribute, default=None):
    """Return ``attribute`` from the named module, or ``default``.

    Handy when the module or attribute name is only known at runtime.
    """
    module = load_module(module_name_to_load)
    return getattr(module, attribute, default)


def main():
    """Small demo of the different import styles in action."""
    print("Module name when run directly:", module_name())
    print("Is main module:", is_main_module())
    print("Circle area (radius 2):", round(circle_area(2), 2))
    print("Hypotenuse of 3 and 4:", hypotenuse(3, 4))
    print("Square root of 81:", square_root(81))
    print("5! =", factorial_value(5))
    print("GCD of 24 and 36:", greatest_common_divisor(24, 36))
    print("Average of [10, 20, 30]:", average([10, 20, 30]))
    print("Joined path:", join_path_parts("folder", "notes.txt"))
    print("Python version (major, minor):", python_version())
    print("math.pi via runtime loading:", module_attribute("math", "pi"))
    print("Public names here:", ", ".join(public_names()))


if __name__ == "__main__":
    main()
