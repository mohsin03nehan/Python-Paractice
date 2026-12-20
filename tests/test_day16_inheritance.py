"""Tests for Day 16: Inheritance."""

import unittest

from day16_inheritance import (
    Animal,
    Cat,
    Dog,
    Employee,
    Manager,
    Person,
    describe_animal,
    total_salary,
)


class TestAnimalInheritance(unittest.TestCase):
    def test_child_reuses_parent_attributes(self):
        dog = Dog("Buddy", 3, "Labrador")
        self.assertEqual(dog.name, "Buddy")  # set by Animal.__init__
        self.assertEqual(dog.age, 3)
        self.assertEqual(dog.breed, "Labrador")  # Dog's own attribute

    def test_parent_validation_still_applies(self):
        with self.assertRaises(ValueError):
            Dog("   ", 3, "Labrador")
        with self.assertRaises(ValueError):
            Cat("Milo", -1)
        with self.assertRaises(ValueError):
            Dog("Buddy", 3, "  ")

    def test_method_overriding(self):
        self.assertEqual(Animal("Generic", 5).speak(), "...")
        self.assertEqual(Dog("Buddy", 3, "Labrador").speak(), "Woof!")
        self.assertEqual(Cat("Milo", 2).speak(), "Meow!")

    def test_parent_method_uses_child_override(self):
        # introduce() is defined in Animal but calls self.speak(),
        # so each child introduces itself with its own sound.
        self.assertEqual(
            Dog("Buddy", 3, "Labrador").introduce(),
            "I am Buddy, 3 years old. I say Woof!",
        )
        self.assertEqual(
            Cat("Milo", 2).introduce(),
            "I am Milo, 2 years old. I say Meow!",
        )

    def test_child_only_behaviour(self):
        dog = Dog("Buddy", 3, "Labrador")
        self.assertEqual(dog.fetch(), "Buddy fetched the ball.")
        self.assertEqual(dog.fetch("stick"), "Buddy fetched the stick.")
        self.assertFalse(hasattr(Cat("Milo", 2), "fetch"))

    def test_cat_indoor_default(self):
        self.assertTrue(Cat("Milo", 2).indoor)
        self.assertFalse(Cat("Milo", 2, indoor=False).indoor)

    def test_isinstance_and_issubclass(self):
        dog = Dog("Buddy", 3, "Labrador")
        self.assertIsInstance(dog, Dog)
        self.assertIsInstance(dog, Animal)  # a Dog is an Animal
        self.assertNotIsInstance(dog, Cat)
        self.assertTrue(issubclass(Dog, Animal))
        self.assertFalse(issubclass(Animal, Dog))

    def test_str_is_overridden_per_class(self):
        self.assertEqual(str(Animal("Generic", 5)), "Animal(Generic, age=5)")
        self.assertEqual(
            str(Dog("Buddy", 3, "Labrador")),
            "Dog(Buddy, breed=Labrador, age=3)",
        )
        self.assertEqual(
            str(Cat("Milo", 2)), "Cat(Milo, age=2, indoor=True)"
        )

    def test_polymorphism_describe_animal(self):
        animals = [
            Animal("Generic", 5),
            Dog("Buddy", 3, "Labrador"),
            Cat("Milo", 2),
        ]
        self.assertEqual(
            [describe_animal(animal) for animal in animals],
            ["Generic says ...", "Buddy says Woof!", "Milo says Meow!"],
        )


class TestMultilevelInheritance(unittest.TestCase):
    def test_manager_gets_attributes_from_both_parents(self):
        manager = Manager("Sara", "Engineering Manager", 150000, team_size=6)
        self.assertEqual(manager.name, "Sara")  # from Person
        self.assertEqual(manager.title, "Engineering Manager")  # Employee
        self.assertEqual(manager.salary, 150000)  # Employee
        self.assertEqual(manager.team_size, 6)  # Manager itself
        self.assertIsInstance(manager, Employee)
        self.assertIsInstance(manager, Person)

    def test_introduce_extends_parent_versions(self):
        self.assertEqual(Person("Ali").introduce(), "I am Ali.")
        self.assertEqual(
            Employee("Ali", "Developer", 80000).introduce(),
            "I am Ali. I work as a Developer.",
        )
        self.assertEqual(
            Manager("Sara", "Manager", 150000, team_size=6).introduce(),
            "I am Sara. I work as a Manager. I lead a team of 6.",
        )

    def test_annual_salary_and_manager_bonus(self):
        self.assertEqual(
            Employee("Ali", "Developer", 80000).annual_salary(), 960000
        )
        # 150000 x 12 = 1,800,000, plus 10% bonus = 1,980,000.
        self.assertEqual(
            Manager("Sara", "Manager", 150000).annual_salary(), 1980000.0
        )

    def test_invalid_employee_data_is_rejected(self):
        with self.assertRaises(ValueError):
            Employee("Ali", "  ", 80000)
        with self.assertRaises(ValueError):
            Employee("Ali", "Developer", -1)
        with self.assertRaises(ValueError):
            Manager("Sara", "Manager", 150000, team_size=-1)

    def test_total_salary_works_for_both_classes(self):
        staff = [
            Employee("Ali", "Developer", 80000),
            Manager("Sara", "Manager", 150000, team_size=6),
        ]
        self.assertEqual(total_salary(staff), 230000)
        self.assertEqual(total_salary([]), 0)


if __name__ == "__main__":
    unittest.main()
