from abc import ABC, abstractmethod
import math, pytest

class Shape(ABC):
    """Base geometric shape."""
    @abstractmethod
    def area(self) -> float: """Return area."""
    @abstractmethod
    def perimeter(self) -> float: """Return perimeter."""

class Circle(Shape):
    """Circle shape."""
    def __init__(self, r: float):
        if r <= 0: raise ValueError("Invalid radius")
        self.r = r
    def area(self) -> float: return math.pi * self.r ** 2
    def perimeter(self) -> float: return 2 * math.pi * self.r

class Rectangle(Shape):
    """Rectangle shape."""
    def __init__(self, w: float, h: float):
        if w <= 0 or h <= 0: raise ValueError("Invalid sides")
        self.w, self.h = w, h
    def area(self) -> float: return self.w * self.h
    def perimeter(self) -> float: return 2 * (self.w + self.h)

class Triangle(Shape):
    """Triangle shape."""
    def __init__(self, a: float, b: float, c: float):
        if min(a, b, c) <= 0 or a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Invalid triangle")
        self.a, self.b, self.c = a, b, c
    def area(self) -> float:
        s = self.perimeter() / 2
        return math.sqrt(s * (s - self.a) * (s - self.b) * (s - self.c))
    def perimeter(self) -> float: return self.a + self.b + self.c

def total_area(shapes: list[Shape]) -> float:
    """Sum areas of shapes."""
    return sum(s.area() for s in shapes)

def largest(shapes: list[Shape]) -> Shape:
    """Return shape with max area."""
    if not shapes: raise ValueError("Empty list")
    return max(shapes, key=lambda s: s.area())

def sort_by_area(shapes: list[Shape]) -> list[Shape]:
    """Sort shapes by area."""
    return sorted(shapes, key=lambda s: s.area())

if __name__ == "__main__":
    items: list[Shape] = [Circle(2), Rectangle(3, 4), Triangle(3, 4, 5)]
    print(round(total_area(items), 2), type(largest(items)).__name__, len(sort_by_area(items)))

def test_shapes_normal():
    c, r, t = Circle(1), Rectangle(2, 5), Triangle(3, 4, 5)
    assert math.isclose(total_area([c, r, t]), math.pi + 16)
    assert largest([c, r, t]) is r and sort_by_area([c, r, t]) == [c, t, r]

def test_shapes_empty():
    assert total_area([]) == 0
    with pytest.raises(ValueError): largest([])

def test_shapes_invalid():
    with pytest.raises(ValueError): Triangle(1, 2, 10)
