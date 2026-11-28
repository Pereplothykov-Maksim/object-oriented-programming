import pytest


class InvariantError(Exception):
    """Raised when an object invariant (lo <= hi) would be violated."""

    def __init__(self, lo: float, hi: float, message: str = "Invariant lo <= hi violated"):
        self.lo = lo
        self.hi = hi
        super().__init__(f"{message}: lo={lo}, hi={hi}")


class Interval:
    """Closed numeric interval preserving invariant lo <= hi atomically."""

    def __init__(self, lo: float, hi: float):
        if lo > hi:
            raise InvariantError(lo, hi)
        self._lo = lo
        self._hi = hi

    @property
    def lo(self) -> float:
        return self._lo

    @property
    def hi(self) -> float:
        return self._hi

    def shift(self, d: float) -> None:
        """Shift both bounds by d."""
        new_lo, new_hi = self._lo + d, self._hi + d
        if new_lo > new_hi:
            raise InvariantError(new_lo, new_hi)
        self._lo, self._hi = new_lo, new_hi

    def widen(self, k: float) -> None:
        """Expand interval by k on both sides (shrinks if k < 0)."""
        new_lo, new_hi = self._lo - k, self._hi + k
        if new_lo > new_hi:
            raise InvariantError(new_lo, new_hi, "Cannot shrink interval below zero width")
        self._lo, self._hi = new_lo, new_hi

    def set_lo(self, x: float) -> None:
        """Update lower bound if x <= hi."""
        if x > self._hi:
            raise InvariantError(x, self._hi, "New lo exceeds hi")
        self._lo = x


if __name__ == "__main__":
    iv = Interval(2, 10)
    iv.shift(3)
    iv.widen(1)
    print(f"Interval after operations: [{iv.lo}, {iv.hi}]")


def test_interval_normal_and_zero_width():
    iv = Interval(5, 5)
    iv.widen(2)
    assert (iv.lo, iv.hi) == (3, 7)
    iv.shift(-3)
    assert (iv.lo, iv.hi) == (0, 4)
    iv.set_lo(4)
    assert (iv.lo, iv.hi) == (4, 4)


def test_interval_atomic_rollback_on_error():
    iv = Interval(2, 6)
    with pytest.raises(InvariantError) as exc:
        iv.widen(-3)
    assert exc.value.lo == 5 and exc.value.hi == 3
    assert (iv.lo, iv.hi) == (2, 6)

    with pytest.raises(InvariantError):
        iv.set_lo(10)
    assert (iv.lo, iv.hi) == (2, 6)


def test_interval_invalid_init():
    with pytest.raises(InvariantError):
        Interval(10, 5)
