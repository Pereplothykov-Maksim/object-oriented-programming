from abc import ABC, abstractmethod
from dataclasses import dataclass
import pytest


class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...


@dataclass(frozen=True)
class Rectangle(Shape):
    width: float
    height: float

    def __post_init__(self) -> None:
        if self.width <= 0 or self.height <= 0:
            raise ValueError("Dimensions must be positive")

    def with_size(self, width: float, height: float) -> "Rectangle":
        return Rectangle(width, height)

    def area(self) -> float:
        return self.width * self.height


@dataclass(frozen=True)
class Square(Shape):
    side: float

    def __post_init__(self) -> None:
        if self.side <= 0:
            raise ValueError("Side must be positive")

    def area(self) -> float:
        return self.side ** 2


def stretch(rect: Rectangle) -> Rectangle:
    return rect.with_size(5, 4)


def test_lsp_substitution() -> None:
    shapes: list[Shape] = [Rectangle(2, 3), Square(4)]
    assert [s.area() for s in shapes] == [6, 16]


def test_stretch_rectangle() -> None:
    stretched = stretch(Rectangle(1, 1))
    assert stretched.area() == 20


def test_invalid_dimensions() -> None:
    with pytest.raises(ValueError):
        Rectangle(0, 5)
    with pytest.raises(ValueError):
        Square(-2)


if __name__ == "__main__":
    print("Stretched Rectangle area:", stretch(Rectangle(2, 2)).area())
    print("Square(5) area:", Square(5).area())
