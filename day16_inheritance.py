"""Day 16: Inheritance.

Inheritance lets a new class (the child / subclass) reuse the data
and behaviour of an existing class (the parent / base class), then
add or change what is different. It models "is a" relationships:
a Dog *is an* Animal, a Manager *is an* Employee.

Covered here:
- ``class Dog(Animal):`` — creating a subclass
- ``super().__init__(...)`` — running the parent constructor first
- method overriding — the child replaces a parent method
- extending a method — overriding but still calling ``super()``
- multilevel inheritance — Manager -> Employee -> Person
- polymorphism — one function works with many subclasses
- ``isinstance()`` and ``issubclass()`` checks

Nothing runs at import time except the definitions below, so the tests
can import this file safely.
"""

__all__ = [
    "Animal",
    "Dog",
    "Cat",
    "Person",
    "Employee",
    "Manager",
    "describe_animal",
    "total_salary",
]


class Animal:
    """Base class: every animal has a name and can make a sound."""

    def __init__(self, name, age):
        if not name.strip():
            raise ValueError("name cannot be empty")
        if age < 0:
            raise ValueError("age cannot be negative")
        self.name = name.strip()
        self.age = age

    def speak(self):
        """Return the sound this animal makes (children override it)."""
        return "..."

    def introduce(self):
        """Return a short introduction, reusing the child's speak()."""
        return f"I am {self.name}, {self.age} years old. I say {self.speak()}"

    def __str__(self):
        return f"Animal({self.name}, age={self.age})"


class Dog(Animal):
    """A Dog is an Animal with a breed and a louder voice."""

    def __init__(self, name, age, breed):
        # super() runs Animal.__init__, so name/age validation and
        # setup are reused instead of copied.
        super().__init__(name, age)
        if not breed.strip():
            raise ValueError("breed cannot be empty")
        self.breed = breed.strip()

    def speak(self):
        """Override Animal.speak with the dog sound."""
        return "Woof!"

    def fetch(self, item="ball"):
        """Behaviour only dogs have in this example."""
        return f"{self.name} fetched the {item}."

    def __str__(self):
        return f"Dog({self.name}, breed={self.breed}, age={self.age})"


class Cat(Animal):
    """A Cat is an Animal that may be an indoor cat."""

    def __init__(self, name, age, indoor=True):
        super().__init__(name, age)
        self.indoor = indoor

    def speak(self):
        """Override Animal.speak with the cat sound."""
        return "Meow!"

    def __str__(self):
        return f"Cat({self.name}, age={self.age}, indoor={self.indoor})"


class Person:
    """Base class for the multilevel example."""

    def __init__(self, name):
        if not name.strip():
            raise ValueError("name cannot be empty")
        self.name = name.strip()

    def introduce(self):
        return f"I am {self.name}."


class Employee(Person):
    """An Employee is a Person with a job title and a salary."""

    def __init__(self, name, title, salary):
        super().__init__(name)
        if not title.strip():
            raise ValueError("title cannot be empty")
        if salary < 0:
            raise ValueError("salary cannot be negative")
        self.title = title.strip()
        self.salary = salary

    def introduce(self):
        """Extend Person.introduce instead of replacing it fully."""
        return f"{super().introduce()} I work as a {self.title}."

    def annual_salary(self):
        """Return the yearly salary (monthly salary x 12)."""
        return self.salary * 12


class Manager(Employee):
    """A Manager is an Employee who also leads a team.

    This is multilevel inheritance: Manager -> Employee -> Person,
    so a Manager gets attributes from both parents.
    """

    def __init__(self, name, title, salary, team_size=0):
        super().__init__(name, title, salary)
        if team_size < 0:
            raise ValueError("team_size cannot be negative")
        self.team_size = team_size

    def introduce(self):
        return f"{super().introduce()} I lead a team of {self.team_size}."

    def annual_salary(self):
        """Managers get a 10% bonus on top of the yearly salary."""
        return round(super().annual_salary() * 1.10, 2)


def describe_animal(animal):
    """Polymorphism: works for Animal, Dog, Cat — any subclass.

    The same call, ``animal.speak()``, runs a different method
    depending on the object's real class.
    """
    return f"{animal.name} says {animal.speak()}"


def total_salary(employees):
    """Add up monthly salaries; works for Employee and Manager alike."""
    return sum(employee.salary for employee in employees)


def main():
    """Small demo of inheritance, overriding and polymorphism."""
    generic = Animal("Generic", 5)
    dog = Dog("Buddy", 3, "Labrador")
    cat = Cat("Milo", 2)

    for animal in (generic, dog, cat):
        print(animal.introduce())
        print(" ", describe_animal(animal))

    print(dog.fetch("stick"))
    print(f"isinstance(dog, Animal): {isinstance(dog, Animal)}")
    print(f"issubclass(Dog, Animal): {issubclass(Dog, Animal)}")
    print(dog)
    print(cat)

    employee = Employee("Ali", "Developer", 80000)
    manager = Manager("Sara", "Engineering Manager", 150000, team_size=6)
    print(employee.introduce())
    print(manager.introduce())
    print(f"Ali annual: {employee.annual_salary()}")
    print(f"Sara annual (with bonus): {manager.annual_salary()}")
    print(f"Total monthly salary: {total_salary([employee, manager])}")


if __name__ == "__main__":
    main()
