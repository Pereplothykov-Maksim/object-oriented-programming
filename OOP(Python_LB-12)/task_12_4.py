from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True)
class City:
    """Represents a city."""
    name: str


@dataclass(frozen=True)
class Address:
    """Represents a street address linked to a City."""
    street: str
    city: City


class HasCity(Protocol):
    """Protocol decoupling Shipping from Customer/Address/City internals."""

    def city_name(self) -> str:
        """Return destination city name."""
        ...


@dataclass(frozen=True)
class Customer:
    """Low Coupling: delegates city_name() to hide Address -> City traversal."""
    name: str
    address: Address

    def city_name(self) -> str:
        """Return the customer's city name without exposing Address or City."""
        return self.address.city.name


class Shipping:
    """Low Coupling: depends only on HasCity protocol, not on Customer hierarchy."""

    RATES = {"Kyiv": 50.0, "Lviv": 70.0}

    def cost(self, target: HasCity) -> float:
        """Calculate shipping cost for any object providing city_name()."""
        return self.RATES.get(target.city_name(), 100.0)


if __name__ == "__main__":
    cust = Customer("Oleh", Address("Main St 1", City("Kyiv")))

    class Warehouse:
        def city_name(self) -> str:
            return "Lviv"

    ship = Shipping()
    assert ship.cost(cust) == 50.0
    assert ship.cost(Warehouse()) == 70.0
    assert cust.city_name() == "Kyiv"
    print("12.4 OK | Kyiv cost:", ship.cost(cust), "| Warehouse cost:", ship.cost(Warehouse()))
