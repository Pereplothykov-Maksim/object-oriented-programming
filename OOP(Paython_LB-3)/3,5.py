import pytest


class Rectangle:
    """Rectangle with positive dimensions and computed area/perimeter."""

    def __init__(self, width: float, height: float) -> None:
        """Initialize rectangle dimensions."""
        self.width = width
        self.height = height

    @property
    def width(self) -> float:
        """Get width."""
        return self._width

    @width.setter
    def width(self, value: float) -> None:
        """Set strictly positive width."""
        if value <= 0:
            raise ValueError("Width must be positive.")
        self._width = float(value)

    @property
    def height(self) -> float:
        """Get height."""
        return self._height

    @height.setter
    def height(self, value: float) -> None:
        """Set strictly positive height."""
        if value <= 0:
            raise ValueError("Height must be positive.")
        self._height = float(value)

    @property
    def area(self) -> float:
        """Calculate rectangle area."""
        return self._width * self._height

    @property
    def perimeter(self) -> float:
        """Calculate rectangle perimeter."""
        return 2 * (self._width + self._height)


def test_rectangle() -> None:
    """Test area/perimeter calculations, small positive values, and errors."""
    r = Rectangle(3, 4)
    assert r.area == 12.0
    assert r.perimeter == 14.0

    r.width = 0.001
    assert r.area == pytest.approx(0.004)

    with pytest.raises(ValueError):
        Rectangle(0, 5)
    with pytest.raises(ValueError):
        r.height = -2


if __name__ == "__main__":
    r = Rectangle(3, 4)
    print(f"Area: {r.area}, Perimeter: {r.perimeter}")
    test_rectangle()

