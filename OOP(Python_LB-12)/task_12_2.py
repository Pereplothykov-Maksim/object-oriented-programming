from dataclasses import dataclass


@dataclass(frozen=True)
class Enrollment:
    """Represents a student's enrollment in a course."""
    student: str
    course_title: str


class Course:
    """Creator: records and manages enrollments, so it creates Enrollment instances."""

    def __init__(self, title: str, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("Capacity must be positive")
        self.title = title
        self._capacity = capacity
        self._enrollments: list[Enrollment] = []

    def enroll(self, student: str) -> Enrollment:
        """Create and store an Enrollment if capacity allows and student is not duplicate."""
        if any(e.student == student for e in self._enrollments):
            raise ValueError(f"{student} is already enrolled")
        if len(self._enrollments) >= self._capacity:
            raise ValueError("Course capacity reached")
        enrollment = Enrollment(student, self.title)
        self._enrollments.append(enrollment)
        return enrollment

    def students(self) -> tuple[str, ...]:
        """Return an immutable tuple of enrolled student names."""
        return tuple(e.student for e in self._enrollments)


if __name__ == "__main__":
    course = Course("Python OOP", capacity=2)
    e1 = course.enroll("Alice")
    course.enroll("Bob")

    assert e1 == Enrollment("Alice", "Python OOP")
    assert course.students() == ("Alice", "Bob")
    try:
        course.enroll("Alice")
        assert False
    except ValueError:
        pass
    print("12.2 OK | Enrolled:", course.students())
