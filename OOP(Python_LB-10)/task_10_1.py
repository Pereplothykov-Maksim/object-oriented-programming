from dataclasses import asdict, dataclass, field, replace
import pytest


@dataclass(order=True)
class Point:
    """Represents a 2D point with automatic comparison and ordering."""

    x: float
    y: float


@dataclass
class Student:
    """Represents a student with a name, group, and a list of grades."""

    name: str
    group: str = "KN-21"
    grades: list[int] = field(default_factory=list)


def demo() -> None:
    """Demonstrate Point ordering, Student defaults, asdict(), and replace()."""
    print("=== Task 10.1 Demo ===")
    p1 = Point(2.0, 3.0)
    p2 = Point(1.0, 5.0)
    p3 = Point(2.0, 1.0)
    print("Points:", [p1, p2, p3])
    print("p1 == Point(2.0, 3.0):", p1 == Point(2.0, 3.0))
    print("Sorted points:", sorted([p1, p2, p3]))

    s1 = Student("Alice")
    s2 = replace(s1, group="KN-22", grades=[95, 88])
    print("Original student:", s1)
    print("Replaced student:", s2)
    print("As dict:", asdict(s2))


def test_point_ordering_and_equality() -> None:
    """Test automatic __eq__, __repr__, and sorting for Point."""
    p1 = Point(2.0, 3.0)
    p2 = Point(1.0, 5.0)
    p3 = Point(2.0, 1.0)
    p1_copy = Point(2.0, 3.0)

    assert p1 == p1_copy
    assert repr(p1) == "Point(x=2.0, y=3.0)"
    assert sorted([p1, p2, p3]) == [p2, p3, p1]


def test_student_defaults_and_helpers() -> None:
    """Test default values, asdict(), and replace() on Student."""
    s1 = Student("Alice")
    assert s1.group == "KN-21"
    assert s1.grades == []

    s2 = replace(s1, group="KN-22", grades=[95, 88])
    assert s1.group == "KN-21"
    assert s2 == Student("Alice", "KN-22", [95, 88])
    assert asdict(s2) == {"name": "Alice", "group": "KN-22", "grades": [95, 88]}


def test_empty_and_boundary_points() -> None:
    """Test sorting with zero, negative, and identical coordinates."""
    origin = Point(0, 0)
    neg = Point(-1, -1)
    assert sorted([origin, neg, Point(0, 0)]) == [neg, origin, origin]


if __name__ == "__main__":
    demo()
