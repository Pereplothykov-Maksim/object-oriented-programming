from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    """Represents a product with a name and unit price."""
    name: str
    price: float


@dataclass(frozen=True)
class OrderLine:
    """Information Expert: owns product and quantity, so it calculates its own subtotal."""
    product: Product
    qty: int

    def subtotal(self) -> float:
        """Return line total without exposing internal calculation externally."""
        return round(self.product.price * self.qty, 2)


class Order:
    """Information Expert: owns all order lines and discount, so it calculates total."""

    def __init__(self, discount_pct: float = 0.0) -> None:
        if not 0 <= discount_pct <= 100:
            raise ValueError("Discount must be between 0 and 100")
        self._discount_pct = discount_pct
        self._lines: list[OrderLine] = []

    def add_line(self, product: Product, qty: int) -> None:
        """Add a validated product line to the order."""
        if qty <= 0:
            raise ValueError("Quantity must be positive")
        self._lines.append(OrderLine(product, qty))

    def total(self) -> float:
        """Return final order total after applying discount."""
        raw = sum(line.subtotal() for line in self._lines)
        return round(raw * (1 - self._discount_pct / 100), 2)


if __name__ == "__main__":
    p1, p2 = Product("Book", 20.0), Product("Pen", 5.0)
    order = Order(discount_pct=10)
    order.add_line(p1, 2)
    order.add_line(p2, 4)

    assert OrderLine(p1, 3).subtotal() == 60.0
    assert order.total() == 54.0
    assert Order(0).total() == 0.0
    print("12.1 OK | Order total:", order.total())
