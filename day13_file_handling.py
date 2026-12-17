"""Day 13: File Handling.

Reading and writing text files with Python's built-in open() and the
``with`` statement, which closes the file automatically.

Covered here:
- write mode ("w"): create a file, or overwrite it if it exists
- append mode ("a"): add to the end without erasing what is there
- read mode ("r"): read(), readlines(), and reading line by line
- counting lines and words in a file
- safe reading that returns a default instead of crashing

Every function takes a file path, so the tests can use temporary
files and nothing is written when this module is only imported.
"""

from pathlib import Path


def write_text(path, text):
    """Write ``text`` to ``path``, overwriting any existing content.

    Returns the number of characters written.
    """
    with open(path, "w", encoding="utf-8") as file:
        return file.write(text)


def append_text(path, text):
    """Append ``text`` to the end of ``path``, creating it if needed.

    Returns the number of characters written.
    """
    with open(path, "a", encoding="utf-8") as file:
        return file.write(text)


def read_text(path):
    """Return the whole content of ``path`` as one string."""
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


def read_lines(path):
    """Return the lines of ``path`` as a list, without trailing newlines."""
    with open(path, "r", encoding="utf-8") as file:
        return [line.rstrip("\n") for line in file]


def write_lines(path, lines):
    """Write each item of ``lines`` to ``path`` on its own line.

    Returns how many lines were written.
    """
    with open(path, "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")
    return len(lines)


def count_lines(path):
    """Return how many lines ``path`` has (0 for an empty file)."""
    with open(path, "r", encoding="utf-8") as file:
        return sum(1 for _ in file)


def count_words(path):
    """Return how many whitespace-separated words ``path`` contains."""
    return len(read_text(path).split())


def file_exists(path):
    """Return True if ``path`` exists and is a regular file."""
    return Path(path).is_file()


def read_text_or_default(path, default=""):
    """Return the content of ``path``, or ``default`` if it is missing."""
    try:
        return read_text(path)
    except FileNotFoundError:
        return default


def copy_text_file(source, destination):
    """Copy the text content of ``source`` into ``destination``.

    Returns the number of characters copied.
    """
    return write_text(destination, read_text(source))


def main():
    """Small demo using a temporary file, so no stray files are left."""
    import tempfile
    import os

    with tempfile.TemporaryDirectory() as folder:
        demo = os.path.join(folder, "notes.txt")

        write_lines(demo, ["Python is fun", "Files store data"])
        append_text(demo, "Practice every day\n")

        print("--- notes.txt ---")
        print(read_text(demo), end="")
        print("Lines:", count_lines(demo))
        print("Words:", count_words(demo))
        print("Exists:", file_exists(demo))
        print("Missing file gives:", repr(read_text_or_default("nope.txt", "empty")))


if __name__ == "__main__":
    main()
