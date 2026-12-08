from abc import ABC, abstractmethod
from dataclasses import dataclass
import pytest


@dataclass(frozen=True)
class Pizza:
    """Immutable built pizza."""

    size: str
    sauce: str
    toppings: tuple[str, ...]


class AbstractBuilder(ABC):
    """Builder pattern interface."""

    @abstractmethod
    def size(self, val: str) -> "AbstractBuilder": ...

    @abstractmethod
    def sauce(self, val: str) -> "AbstractBuilder": ...

    @abstractmethod
    def topping(self, val: str) -> "AbstractBuilder": ...

    @abstractmethod
    def build(self) -> Pizza: ...


class PizzaBuilder(AbstractBuilder):
    """Builder pattern: constructs immutable Pizza with validation."""

    def __init__(self) -> None:
        self._size: str | None = None
        self._sauce: str | None = None
        self._toppings: list[str] = []

    def size(self, val: str) -> "PizzaBuilder":
        self._size = val.strip()
        return self

    def sauce(self, val: str) -> "PizzaBuilder":
        self._sauce = val.strip()
        return self

    def topping(self, val: str) -> "PizzaBuilder":
        if val.strip():
            self._toppings.append(val.strip())
        return self

    def build(self) -> Pizza:
        if not self._size or not self._sauce:
            raise ValueError("Size and sauce are required")
        return Pizza(self._size, self._sauce, tuple(self._toppings))


class PizzaDirector:
    """Director providing preset pizza recipes."""

    def __init__(self, builder: AbstractBuilder) -> None:
        self._b = builder

    def margherita(self) -> Pizza:
        return self._b.size("M").sauce("Tomato").topping("Cheese").topping("Basil").build()


def test_director_and_frozen() -> None:
    p = PizzaDirector(PizzaBuilder()).margherita()
    assert p == Pizza("M", "Tomato", ("Cheese", "Basil"))
    with pytest.raises(AttributeError):
        p.size = "L"  # type: ignore[misc]


def test_no_toppings() -> None:
    assert PizzaBuilder().size("S").sauce("Cream").build().toppings == ()


def test_missing_required() -> None:
    with pytest.raises(ValueError):
        PizzaBuilder().size("L").build()


if __name__ == "__main__":
    print(PizzaDirector(PizzaBuilder()).margherita())
