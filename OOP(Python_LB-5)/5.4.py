import pytest

class Shape:
    """Base geometric shape."""
    def area(self) -> float: raise NotImplementedError

class Rectangle(Shape):
    """Rectangle shape."""
    def __init__(self, width: float, height: float):
        super().__init__()
        if width <= 0 or height <= 0: raise ValueError("Sides must be > 0")
        self.width, self.height = width, height
    def area(self) -> float: return self.width * self.height

class Square(Rectangle):
    """Square shape inheriting from Rectangle."""
    def __init__(self, side: float):
        super().__init__(side, side)

if __name__ == "__main__":
    r, s = Rectangle(4, 5), Square(6)
    print(f"Rectangle area: {r.area()}, Square area: {s.area()}")

def test_5_4():
    s = Square(5)
    assert isinstance(s, Rectangle) and isinstance(s, Shape) and s.area() == 25
    assert Rectangle(0.5, 2).area() == 1.0
    with pytest.raises(ValueError): Square(0)
