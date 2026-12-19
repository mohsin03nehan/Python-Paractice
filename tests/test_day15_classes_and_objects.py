"""Tests for Day 15: Classes and Objects (OOP)."""

import unittest

from day15_classes_and_objects import BankAccount, Rectangle, Student


class TestStudent(unittest.TestCase):
    def test_attributes_are_stored_per_object(self):
        ali = Student("Ali", 20, [80, 90])
        sara = Student("Sara", 21, [70])
        self.assertEqual(ali.name, "Ali")
        self.assertEqual(sara.age, 21)
        self.assertEqual(ali.marks, [80, 90])
        self.assertEqual(sara.marks, [70])

    def test_name_is_trimmed_and_marks_default_empty(self):
        student = Student("  Zara  ", 19)
        self.assertEqual(student.name, "Zara")
        self.assertEqual(student.marks, [])
        self.assertEqual(student.average(), 0)

    def test_invalid_student_data_is_rejected(self):
        with self.assertRaises(ValueError):
            Student("   ", 20)
        with self.assertRaises(ValueError):
            Student("Ali", -1)
        with self.assertRaises(ValueError):
            Student("Ali", 20, [101])

    def test_add_mark_and_average(self):
        student = Student("Ali", 20)
        student.add_mark(80)
        student.add_mark(100)
        self.assertEqual(student.marks, [80, 100])
        self.assertEqual(student.average(), 90)
        with self.assertRaises(ValueError):
            student.add_mark(-5)

    def test_grade_and_is_passing(self):
        self.assertEqual(Student("A", 20, [95]).grade(), "A")
        self.assertEqual(Student("B", 20, [85]).grade(), "B")
        self.assertEqual(Student("C", 20, [75]).grade(), "C")
        self.assertEqual(Student("D", 20, [65]).grade(), "D")
        self.assertEqual(Student("E", 20, [40]).grade(), "F")
        self.assertTrue(Student("F", 20, [60]).is_passing())
        self.assertFalse(Student("G", 20, [59]).is_passing())

    def test_class_attribute_is_shared(self):
        ali = Student("Ali", 20)
        sara = Student("Sara", 21)
        self.assertEqual(ali.school, Student.school)
        self.assertEqual(sara.school, Student.school)

    def test_total_students_counts_new_objects(self):
        before = Student.total_students
        Student("One", 18)
        Student("Two", 19)
        self.assertEqual(Student.total_students, before + 2)

    def test_introduce_and_str(self):
        student = Student("Ali", 20, [90])
        self.assertEqual(student.introduce(), "I am Ali, 20 years old.")
        self.assertEqual(str(student), "Student(Ali, age=20, grade=A)")

    def test_marks_list_is_copied_not_shared(self):
        marks = [80]
        student = Student("Ali", 20, marks)
        marks.append(50)
        self.assertEqual(student.marks, [80])


class TestBankAccount(unittest.TestCase):
    def test_deposit_and_withdraw_update_balance(self):
        account = BankAccount("Ali", 1000)
        self.assertEqual(account.deposit(500), 1500)
        self.assertEqual(account.withdraw(200), 1300)
        self.assertEqual(account.balance, 1300)

    def test_default_balance_is_zero(self):
        self.assertEqual(BankAccount("Sara").balance, 0)

    def test_invalid_amounts_are_rejected(self):
        account = BankAccount("Ali", 100)
        with self.assertRaises(ValueError):
            account.deposit(0)
        with self.assertRaises(ValueError):
            account.withdraw(-10)
        with self.assertRaises(ValueError):
            account.withdraw(101)  # more than the balance
        self.assertEqual(account.balance, 100)  # unchanged after failures

    def test_invalid_account_data_is_rejected(self):
        with self.assertRaises(ValueError):
            BankAccount("  ")
        with self.assertRaises(ValueError):
            BankAccount("Ali", -1)

    def test_str(self):
        self.assertEqual(
            str(BankAccount("Ali", 250)), "BankAccount(Ali, balance=250)"
        )


class TestRectangle(unittest.TestCase):
    def test_area_and_perimeter(self):
        box = Rectangle(4, 5)
        self.assertEqual(box.area(), 20)
        self.assertEqual(box.perimeter(), 18)

    def test_is_square(self):
        self.assertTrue(Rectangle(3, 3).is_square())
        self.assertFalse(Rectangle(3, 4).is_square())

    def test_scaled_returns_new_object(self):
        box = Rectangle(4, 5)
        bigger = box.scaled(2)
        self.assertEqual((bigger.width, bigger.height), (8, 10))
        self.assertEqual((box.width, box.height), (4, 5))  # original unchanged
        self.assertIsNot(bigger, box)

    def test_invalid_dimensions_are_rejected(self):
        with self.assertRaises(ValueError):
            Rectangle(0, 5)
        with self.assertRaises(ValueError):
            Rectangle(4, -1)
        with self.assertRaises(ValueError):
            Rectangle(4, 5).scaled(0)

    def test_str(self):
        self.assertEqual(str(Rectangle(4, 5)), "Rectangle(4 x 5)")


if __name__ == "__main__":
    unittest.main()
