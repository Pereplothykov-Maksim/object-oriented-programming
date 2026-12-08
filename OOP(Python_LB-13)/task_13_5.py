from abc import ABC, abstractmethod
import pytest


class Beverage(ABC):
    """Component interface for beverages."""

    @abstractmethod
    def description(self) -> str: ...

    @abstractmethod
    def cost(self) -> float: ...


class Espresso(Beverage):
    """Base espresso drink."""

    def description(self) -> str:
        return "Espresso"

    def cost(self) -> float:
        return 2.0


class Tea(Beverage):
    """Base tea drink."""

    def description(self) -> str:
        return "Tea"

    def cost(self) -> float:
        return 1.5


class AddonDecorator(Beverage, ABC):
    """Decorator pattern base wrapper."""

    def __init__(self, item: Beverage) -> None:
        if item is None:
            raise ValueError("Item cannot be None")
        self._item = item


class Milk(AddonDecorator):
    """Milk decorator."""

    def description(self) -> str:
        return f"{self._item.description()}, Milk"

    def cost(self) -> float:
        return round(self._item.cost() + 0.5, 2)


class Sugar(AddonDecorator):
    """Sugar decorator."""

    def description(self) -> str:
        return f"{self._item.description()}, Sugar"

    def cost(self) -> float:
        return round(self._item.cost() + 0.2, 2)


class Caramel(AddonDecorator):
    """Caramel decorator."""

    def description(self) -> str:
        return f"{self._item.description()}, Caramel"

    def cost(self) -> float:
        return round(self._item.cost() + 0.7, 2)


def receipt(drink: Beverage) -> str:
    return f"{drink.description()}: {drink.cost()}"


def test_order_and_double_sugar() -> None:
    d = Sugar(Sugar(Milk(Espresso())))
    assert receipt(d) == "Espresso, Milk, Sugar, Sugar: 2.9"
    assert receipt(Milk(Caramel(Tea()))) == "Tea, Caramel, Milk: 2.7"


def test_extension_addon() -> None:
    class Honey(AddonDecorator):
        def description(self) -> str:
            return f"{self._item.description()}, Honey"

        def cost(self) -> float:
            return round(self._item.cost() + 0.4, 2)

    assert receipt(Honey(Tea())) == "Tea, Honey: 1.9"


def test_invalid_wrap() -> None:
    with pytest.raises(ValueError):
        Milk(None)  # type: ignore[arg-type]


if __name__ == "__main__":
    print(receipt(Sugar(Sugar(Caramel(Espresso())))))
