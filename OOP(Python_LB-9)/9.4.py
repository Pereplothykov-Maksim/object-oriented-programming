from typing import Callable, TypeVar
import pytest

T = TypeVar("T")


class ExecutionError(Exception):
    """Base execution exception."""


class RetryError(ExecutionError):
    """Raised when all retry attempts fail."""

    def __init__(self, attempts: int, errors: list[Exception]):
        self.attempts = attempts
        self.errors = errors
        super().__init__(f"Failed after {attempts} attempts; last error: {errors[-1]}")


def retry(
    fn: Callable[[], T],
    attempts: int = 3,
    exceptions: tuple[type[Exception], ...] = (Exception,),
) -> T:
    """Call fn up to attempts times until it succeeds, otherwise raise RetryError."""
    if attempts < 1:
        raise ValueError("attempts must be >= 1")
    errors: list[Exception] = []
    for _ in range(attempts):
        try:
            return fn()
        except exceptions as exc:
            errors.append(exc)
    raise RetryError(attempts, errors)


if __name__ == "__main__":
    state = {"calls": 0}

    def unstable() -> str:
        state["calls"] += 1
        if state["calls"] < 3:
            raise ConnectionError(f"Temporary failure #{state['calls']}")
        return "Connected!"

    print("Result:", retry(unstable, attempts=3, exceptions=(ConnectionError,)))


def test_retry_succeeds_on_last_attempt():
    calls = 0

    def flaky():
        nonlocal calls
        calls += 1
        if calls < 3:
            raise RuntimeError("boom")
        return "ok"

    assert retry(flaky, attempts=3, exceptions=(RuntimeError,)) == "ok"
    assert calls == 3


def test_retry_exhausted():
    def always_fails():
        raise ValueError("bad")

    with pytest.raises(RetryError) as exc:
        retry(always_fails, attempts=2, exceptions=(ValueError,))
    assert exc.value.attempts == 2
    assert len(exc.value.errors) == 2
    assert all(isinstance(e, ValueError) for e in exc.value.errors)


def test_retry_unhandled_exception_and_invalid_attempts():
    with pytest.raises(KeyError):
        retry(lambda: (_ for _ in ()).throw(KeyError("x")), attempts=3, exceptions=(ValueError,))
    with pytest.raises(ValueError):
        retry(lambda: 1, attempts=0)
