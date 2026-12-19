"""Day 15: Classes and Objects (OOP).

A class is a blueprint; an object is one thing built from that
blueprint. Each object keeps its own data (instance attributes) and
can use the behaviour defined in the class (methods).

Covered here:
- ``class`` and creating objects, e.g. ``Student("Ali", 20)``
- ``__init__`` — the constructor that sets up a new object
- ``self`` — the object a method is being called on
- instance attributes (different for every object) versus a class
  attribute (shared by all objects of the class)
- methods that read and change an object's state, with validation
- ``__str__`` — a readable text form of an object

Nothing runs at import time except the definitions below, so the tests
can import this file safely.
"""

__all__ = ["Student", "BankAccount", "Rectangle"]


class Student:
    """A student with a name, age and a list of marks."""

    # Class attribute: one value shared by every Student object.
    school = "Python Practice School"
    total_students = 0

    def __init__(self, name, age, marks=None):
        if not name.strip():
            raise ValueError("name cannot be empty")
        if age < 0:
            raise ValueError("age cannot be negative")
        # Instance attributes: each object gets its own copies.
        self.name = name.strip()
        self.age = age
        self.marks = list(marks) if marks else []
        for mark in self.marks:
            self._check_mark(mark)
        Student.total_students += 1

    @staticmethod
    def _check_mark(mark):
        if not 0 <= mark <= 100:
            raise ValueError("marks must be between 0 and 100")

    def add_mark(self, mark):
        """Add one mark (0-100) to this student's marks."""
        self._check_mark(mark)
        self.marks.append(mark)

    def average(self):
        """Return the average mark, or 0 when there are no marks yet."""
        if not self.marks:
            return 0
        return sum(self.marks) / len(self.marks)

    def grade(self):
        """Return a letter grade based on the average mark."""
        average = self.average()
        if average >= 90:
            return "A"
        if average >= 80:
            return "B"
        if average >= 70:
            return "C"
        if average >= 60:
            return "D"
        return "F"

    def is_passing(self):
        """Return True when the average mark is at least 60."""
        return self.average() >= 60

    def introduce(self):
        """Return a short introduction sentence for this student."""
        return f"I am {self.name}, {self.age} years old."

    def __str__(self):
        return f"Student({self.name}, age={self.age}, grade={self.grade()})"


class BankAccount:
    """A simple bank account that guards its own balance."""

    def __init__(self, owner, balance=0):
        if not owner.strip():
            raise ValueError("owner cannot be empty")
        if balance < 0:
            raise ValueError("starting balance cannot be negative")
        self.owner = owner.strip()
        self.balance = balance

    def deposit(self, amount):
        """Add money to the account and return the new balance."""
        if amount <= 0:
            raise ValueError("deposit amount must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount):
        """Take money out and return the new balance.

        Raises ValueError for a non-positive amount or when the
        account does not hold enough money.
        """
        if amount <= 0:
            raise ValueError("withdrawal amount must be positive")
        if amount > self.balance:
            raise ValueError("insufficient balance")
        self.balance -= amount
        return self.balance

    def __str__(self):
        return f"BankAccount({self.owner}, balance={self.balance})"


class Rectangle:
    """A rectangle defined by its width and height."""

    def __init__(self, width, height):
        if width <= 0 or height <= 0:
            raise ValueError("width and height must be positive")
        self.width = width
        self.height = height

    def area(self):
        """Return width x height."""
        return self.width * self.height

    def perimeter(self):
        """Return the distance around the rectangle."""
        return 2 * (self.width + self.height)

    def is_square(self):
        """Return True when width and height are equal."""
        return self.width == self.height

    def scaled(self, factor):
        """Return a NEW Rectangle scaled by ``factor``.

        The original object is left unchanged — objects can create
        other objects of their own class.
        """
        if factor <= 0:
            raise ValueError("scale factor must be positive")
        return Rectangle(self.width * factor, self.height * factor)

    def __str__(self):
        return f"Rectangle({self.width} x {self.height})"


def main():
    """Small demo of creating and using objects."""
    ali = Student("Ali", 20, [85, 90, 78])
    sara = Student("Sara", 21)
    sara.add_mark(95)
    sara.add_mark(88)

    print(ali.introduce())
    print(f"{ali.name}: average {ali.average():.1f}, grade {ali.grade()}")
    print(f"{sara.name}: average {sara.average():.1f}, grade {sara.grade()}")
    print(f"School (shared): {Student.school}")
    print(f"Students created: {Student.total_students}")
    print(ali)  # uses __str__

    account = BankAccount("Ali", 1000)
    account.deposit(500)
    account.withdraw(200)
    print(account)

    box = Rectangle(4, 5)
    print(f"{box}: area {box.area()}, perimeter {box.perimeter()}")
    print(f"Scaled x2: {box.scaled(2)}, original still {box}")


if __name__ == "__main__":
    main()
