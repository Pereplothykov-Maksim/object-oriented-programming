from collections import defaultdict
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from typing import TypeVar
import pytest

T = TypeVar("T")
K = TypeVar("K")


@dataclass(frozen=True)
class Employee:
    """Represents an employee with department and salary."""

    name: str
    dept: str
    salary: float


def sort_by_dept_and_salary(employees: Iterable[Employee]) -> list[Employee]:
    """Sort employees by department ascending, then by salary descending."""
    return sorted(employees, key=lambda e: (e.dept, -e.salary))


def group_by(items: Iterable[T], key: Callable[[T], K]) -> dict[K, list[T]]:
    """Group items into a dictionary keyed by the result of key(item)."""
    grouped: dict[K, list[T]] = defaultdict(list)
    for item in items:
        grouped[key(item)].append(item)
    return dict(grouped)


def top_n(employees: Iterable[Employee], n: int) -> list[Employee]:
    """Return the top n highest-paid employees."""
    if n < 0:
        raise ValueError("n must be non-negative.")
    if n == 0:
        return []
    return sorted(employees, key=lambda e: e.salary, reverse=True)[:n]


def dept_totals(employees: Iterable[Employee]) -> dict[str, float]:
    """Calculate total salary expenditure per department."""
    totals: dict[str, float] = defaultdict(float)
    for emp in employees:
        totals[emp.dept] = round(totals[emp.dept] + emp.salary, 2)
    return dict(totals)


def demo() -> None:
    """Demonstrate Employee sorting, grouping, top_n, and dept_totals."""
    print("=== Task 10.9 Demo ===")
    staff = [
        Employee("Alice", "IT", 4000.0),
        Employee("Bob", "HR", 2500.0),
        Employee("Charlie", "IT", 5000.0),
        Employee("Diana", "HR", 3000.0),
    ]
    print("Sorted (dept asc, salary desc):", sort_by_dept_and_salary(staff))
    print("Grouped by dept:", group_by(staff, key=lambda e: e.dept))
    print("Top 2 earners:", top_n(staff, 2))
    print("Department salary totals:", dept_totals(staff))


@pytest.fixture
def sample_employees() -> list[Employee]:
    """Provide a standard list of employees for testing."""
    return [
        Employee("Alice", "IT", 4000.0),
        Employee("Bob", "HR", 2500.0),
        Employee("Charlie", "IT", 5000.0),
        Employee("Diana", "HR", 3000.0),
    ]


def test_sorting_and_top_n(sample_employees: list[Employee]) -> None:
    """Test multi-key sorting and top_n selection."""
    sorted_emps = sort_by_dept_and_salary(sample_employees)
    assert [e.name for e in sorted_emps] == ["Diana", "Bob", "Charlie", "Alice"]
    assert [e.name for e in top_n(sample_employees, 2)] == ["Charlie", "Alice"]


def test_grouping_and_totals(sample_employees: list[Employee]) -> None:
    """Test group_by and dept_totals aggregation."""
    grouped = group_by(sample_employees, key=lambda e: e.dept)
    assert len(grouped["IT"]) == 2
    assert len(grouped["HR"]) == 2
    assert dept_totals(sample_employees) == {"IT": 9000.0, "HR": 5500.0}


def test_empty_and_invalid_inputs(sample_employees: list[Employee]) -> None:
    """Test empty iterables, n=0, and negative n."""
    assert sort_by_dept_and_salary([]) == []
    assert group_by([], key=lambda x: x) == {}
    assert dept_totals([]) == {}
    assert top_n(sample_employees, 0) == []

    with pytest.raises(ValueError):
        top_n(sample_employees, -1)


if __name__ == "__main__":
    demo()
