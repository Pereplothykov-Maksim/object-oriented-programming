from typing import Generic, TypeVar, Callable
import pytest

T = TypeVar("T")
U = TypeVar("U")
E = TypeVar("E", bound=Exception)


class ResultError(Exception):
    """Base error for Result operations."""


class Result(Generic[T, E]):
    """Container representing either success (ok) or failure (err)."""

    def __init__(self, value: T | None, error: E | None):
        self._value = value
        self._error = error

    @classmethod
    def ok(cls, value: T) -> "Result[T, E]":
        """Create a successful Result."""
        return cls(value, None)

    @classmethod
    def err(cls, error: E) -> "Result[T, E]":
        """Create a failed Result."""
        return cls(None, error)

    def is_ok(self) -> bool:
        """Return True if Result holds a value."""
        return self._error is None

    def map(self, fn: Callable[[T], U]) -> "Result[U, E]":
        """Transform contained value if ok, otherwise propagate error."""
        if not self.is_ok():
            return Result.err(self._error)  # type: ignore
        try:
            return Result.ok(fn(self._value))  # type: ignore
        except Exception as exc:  # type: ignore
            return Result.err(exc)  # type: ignore

    def unwrap(self) -> T:
        """Return value or raise contained error."""
        if self._error is not None:
            raise self._error
        return self._value  # type: ignore

    def unwrap_or(self, default: T) -> T:
        """Return value if ok, otherwise return default."""
        return self._value if self.is_ok() else default  # type: ignore


def safe_div(a: float, b: float) -> Result[float, ZeroDivisionError]:
    """Divide a by b returning Result."""
    if b == 0:
        return Result.err(ZeroDivisionError("Division by zero"))
    return Result.ok(a / b)


def parse_int(s: str) -> Result[int, ValueError]:
    """Parse string into int returning Result."""
    try:
        return Result.ok(int(s))
    except ValueError as exc:
        return Result.err(exc)


if __name__ == "__main__":
    print("safe_div(10, 2) ->", safe_div(10, 2).map(lambda x: x * 3).unwrap())
    print("safe_div(10, 0) ->", safe_div(10, 0).unwrap_or(-1))
    print("parse_int('abc') ->", parse_int("abc").is_ok())


def test_result_ok_and_map():
    res = parse_int("21").map(lambda x: x * 2)
    assert res.is_ok() and res.unwrap() == 42


def test_result_err_and_unwrap():
    res = safe_div(5, 0)
    assert not res.is_ok()
    assert res.unwrap_or(0.0) == 0.0
    with pytest.raises(ZeroDivisionError):
        res.unwrap()


def test_parse_int_invalid():
    res = parse_int("not_a_number")
    assert not res.is_ok()
    with pytest.raises(ValueError):
        res.unwrap()
