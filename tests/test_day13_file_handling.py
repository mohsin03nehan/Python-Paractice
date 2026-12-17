"""Tests for Day 13: File Handling."""

import os
import tempfile
import unittest

from day13_file_handling import (
    append_text,
    copy_text_file,
    count_lines,
    count_words,
    file_exists,
    read_lines,
    read_text,
    read_text_or_default,
    write_lines,
    write_text,
)


class TestFileHandling(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.folder.name, "sample.txt")

    def tearDown(self):
        self.folder.cleanup()

    def test_write_and_read_text(self):
        written = write_text(self.path, "Hello, Python!")
        self.assertEqual(written, len("Hello, Python!"))
        self.assertEqual(read_text(self.path), "Hello, Python!")

    def test_write_overwrites_existing_content(self):
        write_text(self.path, "old content that is longer")
        write_text(self.path, "new")
        self.assertEqual(read_text(self.path), "new")

    def test_append_adds_without_erasing(self):
        write_text(self.path, "first\n")
        append_text(self.path, "second\n")
        self.assertEqual(read_text(self.path), "first\nsecond\n")

    def test_append_creates_missing_file(self):
        append_text(self.path, "created by append")
        self.assertEqual(read_text(self.path), "created by append")

    def test_write_and_read_lines(self):
        count = write_lines(self.path, ["one", "two", "three"])
        self.assertEqual(count, 3)
        self.assertEqual(read_lines(self.path), ["one", "two", "three"])

    def test_read_lines_empty_file(self):
        write_text(self.path, "")
        self.assertEqual(read_lines(self.path), [])

    def test_count_lines(self):
        write_lines(self.path, ["a", "b", "c", "d"])
        self.assertEqual(count_lines(self.path), 4)

    def test_count_lines_empty_file(self):
        write_text(self.path, "")
        self.assertEqual(count_lines(self.path), 0)

    def test_count_words(self):
        write_text(self.path, "Python is fun to learn")
        self.assertEqual(count_words(self.path), 5)

    def test_file_exists(self):
        self.assertFalse(file_exists(self.path))
        write_text(self.path, "here")
        self.assertTrue(file_exists(self.path))

    def test_read_text_or_default_missing(self):
        missing = os.path.join(self.folder.name, "missing.txt")
        self.assertEqual(read_text_or_default(missing), "")
        self.assertEqual(read_text_or_default(missing, "fallback"), "fallback")

    def test_read_text_or_default_existing(self):
        write_text(self.path, "real content")
        self.assertEqual(read_text_or_default(self.path, "fallback"), "real content")

    def test_read_missing_file_raises(self):
        missing = os.path.join(self.folder.name, "missing.txt")
        with self.assertRaises(FileNotFoundError):
            read_text(missing)

    def test_copy_text_file(self):
        destination = os.path.join(self.folder.name, "copy.txt")
        write_text(self.path, "copy me please")
        copied = copy_text_file(self.path, destination)
        self.assertEqual(copied, len("copy me please"))
        self.assertEqual(read_text(destination), "copy me please")


if __name__ == "__main__":
    unittest.main()
