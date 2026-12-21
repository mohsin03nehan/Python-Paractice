"""Day 17: Dunder Methods.

Dunder (double underscore) methods, also called magic methods, let
your own classes work with Python's built-in syntax and functions.
When you write ``len(obj)``, ``a + b`` or ``print(obj)``, Python
looks for a matching dunder method on the object's class.

Covered here:
- ``__str__``  — friendly text for ``print()`` and ``str()``
- ``__repr__`` — developer text for debugging and ``repr()``
- ``__eq__`` / ``__lt__`` — ``==`` and ``<`` comparisons (and sorting)
- ``__hash__`` — lets equal objects work in sets / dict keys
- ``__len__`` / ``__contains__`` / ``__getitem__`` / ``__iter__``
  — ``len()``, ``in``, ``obj[i]`` and ``for`` loops
- ``__add__`` / ``__sub__`` / ``__mul__`` — arithmetic with ``+ - *``
- ``__bool__`` — truthiness in ``if obj:``
- ``__abs__`` — ``abs()``

Nothing runs at import time except the definitions below, so the tests
can import this file safely.
"""

import math

__all__ = ["Book", "Playlist", "Vector"]


class Book:
    """A book that can be printed, compared and sorted by length."""

    def __init__(self, title, author, pages):
        if not title.strip():
            raise ValueError("title cannot be empty")
        if not author.strip():
            raise ValueError("author cannot be empty")
        if pages <= 0:
            raise ValueError("pages must be positive")
        self.title = title.strip()
        self.author = author.strip()
        self.pages = pages

    def __str__(self):
        """Friendly text, used by print() and str()."""
        return f"{self.title} by {self.author} ({self.pages} pages)"

    def __repr__(self):
        """Developer text, used by repr() and in lists/debugging."""
        return (
            f"Book(title={self.title!r}, author={self.author!r}, "
            f"pages={self.pages})"
        )

    def __eq__(self, other):
        """Two books are equal when all their data is equal."""
        if not isinstance(other, Book):
            return NotImplemented
        return (
            self.title == other.title
            and self.author == other.author
            and self.pages == other.pages
        )

    def __hash__(self):
        # Defining __eq__ makes Python set __hash__ to None unless we
        # define it. Equal books must have equal hashes, so hash the
        # same data that __eq__ compares.
        return hash((self.title, self.author, self.pages))

    def __lt__(self, other):
        """Shorter books sort first; title breaks a page-count tie."""
        if not isinstance(other, Book):
            return NotImplemented
        return (self.pages, self.title) < (other.pages, other.title)

    def __len__(self):
        """len(book) returns the number of pages."""
        return self.pages


class Playlist:
    """A named list of songs that behaves like a small collection."""

    def __init__(self, name, songs=None):
        if not name.strip():
            raise ValueError("name cannot be empty")
        self.name = name.strip()
        # Copy the list so later changes outside do not affect us.
        self.songs = list(songs) if songs is not None else []

    def add(self, song):
        """Add one song to the end of the playlist."""
        if not song.strip():
            raise ValueError("song cannot be empty")
        self.songs.append(song.strip())

    def __str__(self):
        return f"Playlist '{self.name}' ({len(self)} songs)"

    def __repr__(self):
        return f"Playlist(name={self.name!r}, songs={self.songs!r})"

    def __len__(self):
        """len(playlist) is the number of songs."""
        return len(self.songs)

    def __contains__(self, song):
        """Support ``"song" in playlist``."""
        return song in self.songs

    def __getitem__(self, index):
        """Support playlist[0], playlist[-1] and playlist[1:3]."""
        return self.songs[index]

    def __iter__(self):
        """Support ``for song in playlist:``."""
        return iter(self.songs)

    def __bool__(self):
        """An empty playlist is falsy, like an empty list."""
        return bool(self.songs)

    def __eq__(self, other):
        if not isinstance(other, Playlist):
            return NotImplemented
        return self.name == other.name and self.songs == other.songs

    def __add__(self, other):
        """playlist_a + playlist_b returns a new combined playlist."""
        if not isinstance(other, Playlist):
            return NotImplemented
        return Playlist(
            f"{self.name} + {other.name}", self.songs + other.songs
        )


class Vector:
    """A simple 2D vector with arithmetic dunder methods."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return f"Vector(x={self.x!r}, y={self.y!r})"

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented
        return self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))

    def __add__(self, other):
        """Vector + Vector adds component by component."""
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        """Vector - Vector subtracts component by component."""
        if not isinstance(other, Vector):
            return NotImplemented
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar):
        """Vector * number scales both components."""
        if not isinstance(scalar, (int, float)):
            return NotImplemented
        return Vector(self.x * scalar, self.y * scalar)

    # 3 * vector works too, by reusing __mul__.
    __rmul__ = __mul__

    def __abs__(self):
        """abs(vector) is its length (magnitude)."""
        return math.hypot(self.x, self.y)

    def __bool__(self):
        """The zero vector (0, 0) is falsy; any other vector is truthy."""
        return self.x != 0 or self.y != 0


def main():
    """Small demo of dunder methods in everyday syntax."""
    book = Book("Python Basics", "Ali Ahmed", 250)
    other = Book("Python Basics", "Ali Ahmed", 250)
    print(book)               # __str__
    print(repr(book))         # __repr__
    print(f"book == other: {book == other}")   # __eq__
    print(f"len(book): {len(book)}")           # __len__

    books = [
        Book("Long Guide", "Sara Khan", 500),
        Book("Quick Start", "Ali Ahmed", 120),
        book,
    ]
    print("Sorted by pages:")
    for item in sorted(books):  # sorting uses __lt__
        print(" ", item)

    playlist = Playlist("Favourites", ["Song A", "Song B"])
    playlist.add("Song C")
    print(playlist)                       # __str__ + __len__
    print(f"len(playlist): {len(playlist)}")
    print(f"'Song B' in playlist: {'Song B' in playlist}")  # __contains__
    print(f"playlist[0]: {playlist[0]}")  # __getitem__
    for song in playlist:                 # __iter__
        print(" ", song)
    print(f"bool(Playlist('Empty')): {bool(Playlist('Empty'))}")

    combined = playlist + Playlist("More", ["Song D"])  # __add__
    print(combined, list(combined))

    first = Vector(3, 4)
    second = Vector(1, 2)
    print(f"{first} + {second} = {first + second}")
    print(f"{first} - {second} = {first - second}")
    print(f"{first} * 2 = {first * 2}, 2 * {first} = {2 * first}")
    print(f"abs({first}): {abs(first)}")
    print(f"bool(Vector(0, 0)): {bool(Vector(0, 0))}")


if __name__ == "__main__":
    main()
