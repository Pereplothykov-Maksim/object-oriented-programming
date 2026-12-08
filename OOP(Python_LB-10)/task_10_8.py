from dataclasses import dataclass
from enum import Enum, IntEnum
from typing import Optional
import pytest


class Status(Enum):
    """Workflow status of a task."""

    TODO = "todo"
    DOING = "doing"
    DONE = "done"


class Priority(IntEnum):
    """Numeric task priority allowing direct comparison."""

    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4


@dataclass
class Task:
    """Represents a trackable task with priority and status."""

    title: str
    priority: Priority = Priority.MEDIUM
    status: Status = Status.TODO

    def advance(self) -> None:
        """Move task to the next status: TODO -> DOING -> DONE."""
        if self.status == Status.TODO:
            self.status = Status.DOING
        elif self.status == Status.DOING:
            self.status = Status.DONE
        else:
            raise ValueError("Task is already DONE and cannot advance further.")


def by_status(tasks: list[Task], status: Status) -> list[Task]:
    """Filter tasks matching the specified status."""
    return [t for t in tasks if t.status == status]


def next_task(tasks: list[Task]) -> Optional[Task]:
    """Return the highest-priority unfinished task, or None if all are done."""
    unfinished = [t for t in tasks if t.status != Status.DONE]
    if not unfinished:
        return None
    return max(unfinished, key=lambda t: t.priority)


def demo() -> None:
    """Demonstrate Task workflow, filtering by status, and next_task selection."""
    print("=== Task 10.8 Demo ===")
    t1 = Task("Write docs", Priority.LOW, Status.TODO)
    t2 = Task("Fix production bug", Priority.CRITICAL, Status.DONE)
    t3 = Task("Implement API", Priority.HIGH, Status.DOING)

    tasks = [t1, t2, t3]
    print("All tasks:", tasks)
    print("TODO tasks:", by_status(tasks, Status.TODO))
    print("Next recommended task:", next_task(tasks))

    t1.advance()
    print("t1 after advance():", t1)


def test_task_advance_lifecycle() -> None:
    """Test advancing a task through all statuses and erroring after DONE."""
    task = Task("Write unit tests", Priority.HIGH)
    assert task.status == Status.TODO

    task.advance()
    assert task.status == Status.DOING

    task.advance()
    assert task.status == Status.DONE

    with pytest.raises(ValueError):
        task.advance()


def test_filtering_and_next_task() -> None:
    """Test by_status and next_task selection among mixed tasks."""
    t1 = Task("Low TODO", Priority.LOW, Status.TODO)
    t2 = Task("Critical DONE", Priority.CRITICAL, Status.DONE)
    t3 = Task("High DOING", Priority.HIGH, Status.DOING)

    tasks = [t1, t2, t3]
    assert by_status(tasks, Status.TODO) == [t1]
    assert next_task(tasks) is t3


def test_next_task_empty_or_all_done() -> None:
    """Test boundary cases where no unfinished tasks exist."""
    assert next_task([]) is None
    done_tasks = [Task("Finished", Priority.HIGH, Status.DONE)]
    assert next_task(done_tasks) is None


if __name__ == "__main__":
    demo()
