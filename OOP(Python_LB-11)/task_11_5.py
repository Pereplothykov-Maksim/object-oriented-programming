from abc import ABC, abstractmethod
import pytest


class Discount(ABC):
    @abstractmethod
    def apply(self, amount: float) -> float: ...


class RegularDiscount(Discount):
    def apply(self, amount: float) -> float:
        return round(amount, 2)


class VipDiscount(Discount):
    def apply(self, amount: float) -> float:
        return round(amount * 0.80, 2)


class StudentDiscount(Discount):
    def apply(self, amount: float) -> float:
        return round(amount * 0.85, 2)


class EmployeeDiscount(Discount):
    def apply(self, amount: float) -> float:
        return round(amount * 0.70, 2)


def price(amount: float, discount: Discount) -> float:
    if amount < 0:
        raise ValueError("Negative amount")
    return discount.apply(amount)


def test_existing_discounts() -> None:
    assert price(100, RegularDiscount()) == 100.0
    assert price(100, VipDiscount()) == 80.0
    assert price(100, StudentDiscount()) == 85.0


def test_employee_extension() -> None:
    assert price(200, EmployeeDiscount()) == 140.0


def test_edge_and_invalid() -> None:
    assert price(0, VipDiscount()) == 0.0
    with pytest.raises(ValueError):
        price(-5, RegularDiscount())


if __name__ == "__main__":
    for d in (RegularDiscount(), StudentDiscount(), VipDiscount(), EmployeeDiscount()):
        print(type(d).__name__, "->", price(1000, d))
