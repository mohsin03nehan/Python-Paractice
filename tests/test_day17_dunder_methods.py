"""Tests for Day 17: Dunder Methods."""

import unittest

from day17_dunder_methods import Book, Playlist, Vector


class TestBookDunderMethods(unittest.TestCase):
    def test_str_and_repr(self):
        book = Book("Python Basics", "Ali Ahmed", 250)
        self.assertEqual(
            str(book), "Python Basics by Ali Ahmed (250 pages)"
        )
        self.assertEqual(
            repr(book),
            "Book(title='Python Basics', author='Ali Ahmed', pages=250)",
        )

    def test_equality_and_hash(self):
        first = Book("Python Basics", "Ali Ahmed", 250)
        second = Book("Python Basics", "Ali Ahmed", 250)
        different = Book("Python Basics", "Ali Ahmed", 300)
        self.assertEqual(first, second)
        self.assertNotEqual(first, different)
        self.assertNotEqual(first, "Python Basics")
        # Equal objects must hash equally, so a set keeps only one.
        self.assertEqual(hash(first), hash(second))
        self.assertEqual(len({first, second, different}), 2)

    def test_ordering_and_sorting(self):
        short = Book("Quick Start", "Ali Ahmed", 120)
        medium = Book("Python Basics", "Ali Ahmed", 250)
        long_book = Book("Long Guide", "Sara Khan", 500)
        self.assertTrue(short < medium)
        self.assertTrue(long_book > medium)
        self.assertEqual(
            sorted([long_book, short, medium]),
            [short, medium, long_book],
        )

    def test_len_returns_pages(self):
        self.assertEqual(len(Book("Python Basics", "Ali Ahmed", 250)), 250)

    def test_invalid_book_data_is_rejected(self):
        with self.assertRaises(ValueError):
            Book("  ", "Ali Ahmed", 250)
        with self.assertRaises(ValueError):
            Book("Python Basics", "  ", 250)
        with self.assertRaises(ValueError):
            Book("Python Basics", "Ali Ahmed", 0)


class TestPlaylistDunderMethods(unittest.TestCase):
    def test_len_contains_getitem_and_iter(self):
        playlist = Playlist("Favourites", ["Song A", "Song B"])
        playlist.add("Song C")
        self.assertEqual(len(playlist), 3)
        self.assertIn("Song B", playlist)
        self.assertNotIn("Song Z", playlist)
        self.assertEqual(playlist[0], "Song A")
        self.assertEqual(playlist[-1], "Song C")
        self.assertEqual(playlist[1:], ["Song B", "Song C"])
        self.assertEqual(
            list(playlist), ["Song A", "Song B", "Song C"]
        )

    def test_str_repr_and_bool(self):
        playlist = Playlist("Favourites", ["Song A"])
        self.assertEqual(str(playlist), "Playlist 'Favourites' (1 songs)")
        self.assertEqual(
            repr(playlist),
            "Playlist(name='Favourites', songs=['Song A'])",
        )
        self.assertTrue(bool(playlist))
        self.assertFalse(bool(Playlist("Empty")))

    def test_add_combines_without_changing_originals(self):
        first = Playlist("One", ["Song A"])
        second = Playlist("Two", ["Song B", "Song C"])
        combined = first + second
        self.assertEqual(combined.name, "One + Two")
        self.assertEqual(list(combined), ["Song A", "Song B", "Song C"])
        self.assertEqual(list(first), ["Song A"])  # unchanged
        self.assertEqual(len(second), 2)           # unchanged

    def test_equality(self):
        self.assertEqual(
            Playlist("Mix", ["Song A"]), Playlist("Mix", ["Song A"])
        )
        self.assertNotEqual(
            Playlist("Mix", ["Song A"]), Playlist("Mix", ["Song B"])
        )

    def test_constructor_copies_the_song_list(self):
        songs = ["Song A"]
        playlist = Playlist("Mix", songs)
        songs.append("Song B")
        self.assertEqual(list(playlist), ["Song A"])

    def test_invalid_playlist_data_is_rejected(self):
        with self.assertRaises(ValueError):
            Playlist("  ")
        with self.assertRaises(ValueError):
            Playlist("Mix").add("  ")


class TestVectorDunderMethods(unittest.TestCase):
    def test_str_repr_and_equality(self):
        vector = Vector(3, 4)
        self.assertEqual(str(vector), "(3, 4)")
        self.assertEqual(repr(vector), "Vector(x=3, y=4)")
        self.assertEqual(vector, Vector(3, 4))
        self.assertNotEqual(vector, Vector(4, 3))
        self.assertEqual(len({vector, Vector(3, 4)}), 1)

    def test_add_and_subtract(self):
        self.assertEqual(Vector(3, 4) + Vector(1, 2), Vector(4, 6))
        self.assertEqual(Vector(3, 4) - Vector(1, 2), Vector(2, 2))

    def test_scalar_multiplication_both_ways(self):
        self.assertEqual(Vector(3, 4) * 2, Vector(6, 8))
        self.assertEqual(2 * Vector(3, 4), Vector(6, 8))
        self.assertEqual(Vector(3, 4) * 0.5, Vector(1.5, 2.0))

    def test_abs_and_bool(self):
        self.assertEqual(abs(Vector(3, 4)), 5.0)
        self.assertEqual(abs(Vector(0, 0)), 0.0)
        self.assertTrue(bool(Vector(0, 1)))
        self.assertFalse(bool(Vector(0, 0)))

    def test_unsupported_operands_raise_type_error(self):
        with self.assertRaises(TypeError):
            Vector(1, 2) + 5
        with self.assertRaises(TypeError):
            Vector(1, 2) * "two"


if __name__ == "__main__":
    unittest.main()
