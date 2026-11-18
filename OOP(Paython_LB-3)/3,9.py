import math
import pytest


class Circle:
    """Circle with cached area calculation and compute counter."""

    def __init__(self, radius: float) -> None:
        """Initialize circle and reset cache."""
        self._cached_area: float | None = None
        self.compute_count = 0
        self.radius = radius

    @property
    def radius(self) -> float:
        """Get radius."""
        return self._radius

    @radius.setter
    def radius(self, value: float) -> None:
        """Set positive radius and invalidate area cache."""
        if value <= 0:
            raise ValueError("Radius must be positive.")
        self._radius = float(value)
        self._cached_area = None

    @property
    def area(self) -> float:
        """Return cached area or recompute if radius changed."""
        if self._cached_area is None:
            self._cached_area = math.pi * (self._radius ** 2)
            self.compute_count += 1
        return self._cached_area


def test_circle() -> None:
    """Test area caching, recomputation on radius change, and errors."""
    c = Circle(2.0)
    _ = c.area
    _ = c.area
    assert c.compute_count == 1

    c.radius = 3.0
    assert c.area == pytest.approx(math.pi * 9)
    assert c.compute_count == 2

    with pytest.raises(ValueError):
        c.radius = 0


if __name__ == "__main__":
    c = Circle(5.0)
    print(f"Area: {c.area:.2f}, Compute count: {c.compute_count}")
    _ = c.area
    print(f"After second read, compute count: {c.compute_count}")
    test_circle()
