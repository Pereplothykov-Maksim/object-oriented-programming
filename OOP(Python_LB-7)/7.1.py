from abc import ABC, abstractmethod
import math, pytest

class Shape(ABC):
    """Abstract geometric shape."""
    @abstractmethod
    def area(self) -> float: """Return area."""
    @abstractmethod
    def perimeter(self) -> float: """Return perimeter."""
    def describe(self) -> str:
        return f"{type(self).__name__}: area={self.area():.2f}, perimeter={self.perimeter():.2f}"

class Rect(Shape):
    """Rectangle shape."""
    def __init__(self, w: float, h: float):
        if w <= 0 or h <= 0: raise ValueError("Invalid dimensions")
        self.w, self.h = w, h
    def area(self) -> float: return self.w * self.h
    def perimeter(self) -> float: return 2 * (self.w + self.h)

class Circle(Shape):
    """Circle shape."""
    def __init__(self, r: float):
        if r <= 0: raise ValueError("Invalid radius")
        self.r = r
    def area(self) -> float: return math.pi * self.r ** 2
    def perimeter(self) -> float: return 2 * math.pi * self.r

if __name__ == "__main__":
    shapes: list[Shape] = [Rect(4, 5), Circle(3)]
    for s in shapes:
        print(s.describe())

def test_shapes_normal():
    r, c = Rect(2, 5), Circle(1)
    assert r.area() == 10 and "area=10.00" in r.describe()
    assert math.isclose(c.perimeter(), 2 * math.pi)

def test_shape_abstract_error():
    with pytest.raises(TypeError):
        Shape()  # type: ignore

def test_shapes_invalid_values():
    with pytest.raises(ValueError): Rect(0, 5)
    with pytest.raises(ValueError): Circle(-2)
