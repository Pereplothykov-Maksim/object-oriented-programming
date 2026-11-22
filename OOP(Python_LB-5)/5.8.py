import pytest

class ReprMixin:
    """Provides automatic __repr__ based on instance attributes."""
    def __repr__(self) -> str:
        attrs = ", ".join(f"{k}={v!r}" for k, v in self.__dict__.items())
        return f"{self.__class__.__name__}({attrs})"

class EqMixin:
    """Provides automatic __eq__ based on class and attributes."""
    def __eq__(self, other: object) -> bool:
        return isinstance(other, self.__class__) and self.__dict__ == other.__dict__

class Point(ReprMixin, EqMixin):
    """2D Point using mixins."""
    def __init__(self, x: float, y: float):
        super().__init__()
        self.x, self.y = x, y

class Book(ReprMixin, EqMixin):
    """Book entity using mixins."""
    def __init__(self, title: str, pages: int):
        super().__init__()
        if pages <= 0: raise ValueError("Pages must be > 0")
        self.title, self.pages = title, pages

if __name__ == "__main__":
    p1, p2 = Point(1, 2), Point(1, 2)
    b = Book("1984", 328)
    print(repr(p1), "Equal:", p1 == p2)
    print(repr(b))

def test_5_8():
    p1, p2 = Point(0, 0), Point(0, 0)
    assert isinstance(p1, ReprMixin) and repr(p1) == "Point(x=0, y=0)"
    assert p1 == p2 and p1 != Book("A", 10)
    with pytest.raises(ValueError): Book("A", 0)
