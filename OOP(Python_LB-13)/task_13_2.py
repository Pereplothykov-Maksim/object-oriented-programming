from abc import ABC, abstractmethod
from collections.abc import Callable
from dataclasses import dataclass
import math
import pytest


class Shape(ABC):
    """Abstract geometric shape."""

    @abstractmethod
    def area(self) -> float: ...


@dataclass(frozen=True)
class Circle(Shape):
    """Circle shape."""

    r: float

    def area(self) -> float:
        if self.r < 0:
            raise ValueError("Negative radius")
        return round(math.pi * self.r ** 2, 2)


@dataclass(frozen=True)
class Rect(Shape):
    """Rectangle shape."""

    w: float
    h: float

    def area(self) -> float:
        if self.w < 0 or self.h < 0:
            raise ValueError("Negative dimension")
        return self.w * self.h


@dataclass(frozen=True)
class Square(Shape):
    """Square shape."""

    s: float

    def area(self) -> float:
        if self.s < 0:
            raise ValueError("Negative side")
        return self.s ** 2


class ShapeFactory:
    """Factory pattern with extensible registry."""

    def __init__(self) -> None:
        self._reg: dict[str, Callable[..., Shape]] = {}
        self.register("circle", Circle)
        self.register("rect", Rect)
        self.register("square", Square)

    def register(self, kind: str, creator: Callable[..., Shape]) -> None:
        self._reg[kind] = creator

    def create(self, kind: str, *args: float) -> Shape:
        if kind not in self._reg:
            raise ValueError(f"Unknown kind: {kind}")
        return self._reg[kind](*args)


def calc_area(shape: Shape) -> float:
    return shape.area()


def test_builtins() -> None:
    f = ShapeFactory()
    assert calc_area(f.create("rect", 3, 4)) == 12
    assert calc_area(f.create("square", 5)) == 25
    assert calc_area(f.create("circle", 0)) == 0.0


def test_extension() -> None:
    @dataclass(frozen=True)
    class Triangle(Shape):
        b: float
        h: float

        def area(self) -> float:
            return 0.5 * self.b * self.h

    f = ShapeFactory()
    f.register("triangle", Triangle)
    assert calc_area(f.create("triangle", 4, 5)) == 10.0


def test_errors() -> None:
    f = ShapeFactory()
    with pytest.raises(ValueError):
        f.create("star", 1)
    with pytest.raises(ValueError):
        calc_area(f.create("square", -1))


if __name__ == "__main__":
    f = ShapeFactory()
    print("Rect:", calc_area(f.create("rect", 3, 4)), "| Circle:", calc_area(f.create("circle", 2)))
