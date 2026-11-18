import pytest


class Student:
    """Student record with immutable ID and tuple-protected grades."""

    def __init__(self, student_id: int, name: str) -> None:
        """Initialize student with ID and name."""
        if student_id <= 0:
            raise ValueError("ID must be positive.")
        self._id = student_id
        self.name = name
        self._grades: list[int] = []

    @property
    def id(self) -> int:
        """Return immutable student ID."""
        return self._id

    @property
    def name(self) -> str:
        """Get student name."""
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        """Set non-empty student name."""
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def grades(self) -> tuple[int, ...]:
        """Return grades as an immutable tuple."""
        return tuple(self._grades)

    def add_grade(self, grade: int) -> None:
        """Append valid grade (1..100)."""
        if not (1 <= grade <= 100):
            raise ValueError("Grade must be between 1 and 100.")
        self._grades.append(grade)


def test_student() -> None:
    """Test immutability of ID/grades, boundary grades, and errors."""
    s = Student(1, "Alice")
    assert s.grades == ()
    s.add_grade(100)
    assert s.grades == (100,)

    with pytest.raises(AttributeError):
        s.id = 2
    with pytest.raises(ValueError):
        s.add_grade(0)


if __name__ == "__main__":
    s = Student(101, "Alice")
    s.add_grade(95)
    s.add_grade(88)
    print(f"ID: {s.id}, Name: {s.name}, Grades: {s.grades}")
    test_student()
