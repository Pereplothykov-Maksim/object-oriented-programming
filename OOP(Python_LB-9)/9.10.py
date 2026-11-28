from typing import Callable, TypeVar
import pytest

T = TypeVar("T")
R = TypeVar("R")


class AppError(Exception):
    """Base application exception."""


class NotFoundError(AppError):
    """Raised by repository when record is missing."""

    def __init__(self, item_id: object):
        self.item_id = item_id
        super().__init__(f"Entity {item_id} not found")


class UserNotFoundError(AppError):
    """Domain-level error when user lookup fails."""

    def __init__(self, user_id: int):
        self.user_id = user_id
        super().__init__(f"User with ID {user_id} does not exist")


class BatchError(AppError):
    """Raised when one or more items fail during batch processing."""

    def __init__(self, errors: list[tuple[object, Exception]]):
        self.errors = errors
        super().__init__(f"Batch finished with {len(errors)} error(s)")


class Repository:
    """In-memory data access layer."""

    def __init__(self, data: dict[int, str]):
        self._data = dict(data)

    def get(self, item_id: int) -> str:
        """Fetch record by ID or raise NotFoundError."""
        if item_id not in self._data:
            raise NotFoundError(item_id)
        return self._data[item_id]


class UserService:
    """Service layer translating storage errors into domain errors."""

    def __init__(self, repo: Repository):
        self._repo = repo

    def get_user(self, user_id: int) -> str:
        """Get user name or raise UserNotFoundError chained from NotFoundError."""
        try:
            return self._repo.get(user_id)
        except NotFoundError as exc:
            raise UserNotFoundError(user_id) from exc


def process_all(items: list[T], fn: Callable[[T], R]) -> list[R]:
    """Process every item; raise BatchError containing all failures if any occurred."""
    results: list[R] = []
    errors: list[tuple[object, Exception]] = []
    for item in items:
        try:
            results.append(fn(item))
        except Exception as exc:
            errors.append((item, exc))
    if errors:
        raise BatchError(errors)
    return results


if __name__ == "__main__":
    service = UserService(Repository({1: "Alice", 2: "Bob"}))
    try:
        process_all([1, 99, 2], service.get_user)
    except BatchError as err:
        print(f"Caught {type(err).__name__}: {err}")
        for failed_id, cause in err.errors:
            print(f" - ID {failed_id}: {cause} (caused by {type(cause.__cause__).__name__})")


def test_user_service_exception_chaining():
    svc = UserService(Repository({1: "Oleh"}))
    assert svc.get_user(1) == "Oleh"
    with pytest.raises(UserNotFoundError) as exc:
        svc.get_user(404)
    assert exc.value.user_id == 404
    assert isinstance(exc.value.__cause__, NotFoundError)


def test_process_all_success_and_empty():
    svc = UserService(Repository({1: "A", 2: "B"}))
    assert process_all([1, 2], svc.get_user) == ["A", "B"]
    assert process_all([], svc.get_user) == []


def test_process_all_batch_error():
    svc = UserService(Repository({1: "A"}))
    with pytest.raises(BatchError) as exc:
        process_all([1, 10, 20], svc.get_user)
    assert len(exc.value.errors) == 2
    assert [item for item, _ in exc.value.errors] == [10, 20]
