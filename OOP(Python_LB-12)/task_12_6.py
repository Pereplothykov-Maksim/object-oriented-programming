from abc import ABC, abstractmethod
from collections.abc import Iterable
from dataclasses import dataclass


class Ticket(ABC):
    """GRASP Polymorphism: handles price variation by ticket type without conditionals."""

    @abstractmethod
    def price(self, base: float) -> float:
        """Return final ticket price from base fare."""


class Adult(Ticket):
    """Standard adult ticket paying 100% of base price."""

    def price(self, base: float) -> float:
        """Return full base price."""
        return round(base, 2)


class Child(Ticket):
    """Child ticket with a 50% discount."""

    def price(self, base: float) -> float:
        """Return 50% of base price."""
        return round(base * 0.5, 2)


class Senior(Ticket):
    """Senior ticket with a 30% discount (pays 70%)."""

    def price(self, base: float) -> float:
        """Return 70% of base price."""
        return round(base * 0.7, 2)


@dataclass(frozen=True)
class Group(Ticket):
    """Group ticket for size people with a 10% discount per person."""

    size: int

    def __post_init__(self) -> None:
        if self.size <= 0:
            raise ValueError("Group size must be positive.")

    def price(self, base: float) -> float:
        """Return total group price with 10% discount."""
        return round(base * self.size * 0.9, 2)


def total(tickets: Iterable[Ticket], base: float) -> float:
    """Sum prices across heterogeneous tickets via polymorphism."""
    if base < 0:
        raise ValueError("Base price cannot be negative.")
    return round(sum(t.price(base) for t in tickets), 2)


if __name__ == "__main__":
    assert total([Adult(), Child(), Senior()], 100.0) == 220.0
    assert total([Group(4)], 100.0) == 360.0
    assert total([], 100.0) == 0.0
    print("Total with group:", total([Adult(), Child(), Senior(), Group(3)], 100.0))
