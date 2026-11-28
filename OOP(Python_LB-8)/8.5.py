from dataclasses import dataclass
import pytest


@dataclass(frozen=True)
class OrderLine:
    """Immutable order line owned by Order (composition)."""

    product: str
    qty: int
    unit_price: float


class Order:
    """Order owning OrderLine items (composition)."""

    def __init__(self):
        self._lines: dict[str, OrderLine] = {}

    def add(self, product: str, qty: int, unit_price: float = 10.0) -> None:
        if not product or qty <= 0 or unit_price < 0:
            raise ValueError("Invalid order line parameters")
        if product in self._lines:
            existing = self._lines[product]
            self._lines[product] = OrderLine(product, existing.qty + qty, existing.unit_price)
        else:
            self._lines[product] = OrderLine(product, qty, unit_price)

    def total(self) -> float:
        return sum(line.qty * line.unit_price for line in self._lines.values())

    def lines(self) -> tuple[OrderLine, ...]:
        return tuple(self._lines.values())


if __name__ == "__main__":
    order = Order()
    order.add("Keyboard", 1, 50.0)
    order.add("Mouse", 2, 25.0)
    order.add("Mouse", 1, 25.0)
    print("Lines:", order.lines())
    print(f"Total: ${order.total():.2f}")


def test_order_merges_same_products():
    o = Order()
    o.add("Book", 2, 15.0)
    o.add("Book", 3, 15.0)
    assert o.lines() == (OrderLine("Book", 5, 15.0),)
    assert o.total() == 75.0


def test_order_empty_and_readonly():
    o = Order()
    assert o.total() == 0 and o.lines() == ()
    o.add("Pen", 1, 2.0)
    assert isinstance(o.lines(), tuple)


def test_order_invalid():
    o = Order()
    with pytest.raises(ValueError):
        o.add("Item", 0, 10.0)
    with pytest.raises(ValueError):
        o.add("", 1, 10.0)
