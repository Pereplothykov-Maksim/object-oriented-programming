import pytest

class Person:
    """Base person class."""
    def __init__(self, surname: str, age: int):
        if not surname or age < 0: raise ValueError("Invalid person data")
        self.surname, self.age = surname, age
    def info(self) -> str: return f"{self.surname}, age {self.age}"

class Student(Person):
    """Student with group."""
    def __init__(self, surname: str, age: int, group: str):
        super().__init__(surname, age)
        self.group = group
    def info(self) -> str: return f"Student: {super().info()}, group {self.group}"

class Teacher(Person):
    """Teacher with department."""
    def __init__(self, surname: str, age: int, dept: str):
        super().__init__(surname, age)
        self.dept = dept
    def info(self) -> str: return f"Teacher: {super().info()}, dept {self.dept}"

def get_students(people: list[Person]) -> list[Student]:
    return [p for p in people if isinstance(p, Student)]

if __name__ == "__main__":
    people = [Student("Koval", 19, "CS-1"), Teacher("Bondar", 45, "Math"), Student("Melnyk", 20, "CS-2")]
    print("Students:", [s.info() for s in get_students(people)])

def test_5_6():
    s, t = Student("Lee", 18, "A1"), Teacher("Kim", 40, "IT")
    assert isinstance(s, Person) and get_students([s, t]) == [s]
    assert get_students([]) == []
    with pytest.raises(ValueError): Student("", 20, "A1")
