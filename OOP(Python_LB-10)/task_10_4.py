from collections.abc import Iterator
import pytest


class Fibonacci:
    """Single-use iterator yielding the first n Fibonacci numbers."""

    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be non-negative.")
        self.n = n
        self._count = 0
        self._a = 0
        self._b = 1

    def __iter__(self) -> "Fibonacci":
        """Return self as an iterator."""
        return self

    def __next__(self) -> int:
        """Return the next Fibonacci number or raise StopIteration."""
        if self._count >= self.n:
            raise StopIteration
        value = self._a
        self._a, self._b = self._b, self._a + self._b
        self._count += 1
        return value


class Countdown:
    """Reusable iterable counting down from n to 1 on every iteration."""

    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be non-negative.")
        self.n = n

    def __iter__(self) -> Iterator[int]:
        """Create a fresh generator/iterator for each traversal."""
        current = self.n
        while current > 0:
            yield current
            current -= 1


def demo() -> None:
    """Demonstrate exhaustible Fibonacci iterator vs reusable Countdown."""
    print("=== Task 10.4 Demo ===")
    fib = Fibonacci(7)
    print("Fibonacci 1st pass:", list(fib))
    print("Fibonacci 2nd pass (exhausted):", list(fib))

    cd = Countdown(5)
    print("Countdown 1st pass:", list(cd))
    print("Countdown 2nd pass (reusable):", list(cd))


def test_fibonacci_exhaustion() -> None:
    """Verify Fibonacci yields n numbers once and is exhausted afterward."""
    fib = Fibonacci(6)
    assert list(fib) == [0, 1, 1, 2, 3, 5]
    assert list(fib) == []


def test_countdown_reusability() -> None:
    """Verify Countdown can be iterated over multiple times."""
    cd = Countdown(4)
    assert list(cd) == [4, 3, 2, 1]
    assert list(cd) == [4, 3, 2, 1]


def test_zero_and_negative_bounds() -> None:
    """Test boundary n=0 and ValueError on negative n."""
    assert list(Fibonacci(0)) == []
    assert list(Countdown(0)) == []

    with pytest.raises(ValueError):
        Fibonacci(-1)
    with pytest.raises(ValueError):
        Countdown(-5)


if __name__ == "__main__":
    demo()
