
class Person:
    """Represents a person."""

    def __init__(self, first_name="", last_name=""):
        """Initializes a person."""
        self.first_name, self.last_name = first_name, last_name

    @classmethod
    def from_full_name(cls, value):
        """Creates person from full name."""
        return cls(*value.split())

    def full_name(self):
        """Returns full name."""
        return f"{self.first_name} {self.last_name}"

    def initials(self):
        """Returns initials."""
        return f"{self.first_name[0]}.{self.last_name[0]}."


p1 = Person("John", "Smith")
p2 = Person.from_full_name("Alice Brown")
p3 = Person.from_full_name("Peter Wilson")
print(p1.full_name())
print(p2.initials())
print(p3.full_name())

assert p1.full_name() == "John Smith"
assert p2.initials() == "A.B."
assert p3.full_name() == "Peter Wilson"
