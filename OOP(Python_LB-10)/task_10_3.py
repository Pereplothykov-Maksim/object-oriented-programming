from dataclasses import dataclass, field
import pytest


@dataclass(frozen=True)
class CartItem:
    """Represents a single line item in a shopping cart."""

    name: str
    price: float
    qty: int


@dataclass
class Cart:
    """Shopping cart managing isolated lists of items per instance."""

    items: list[CartItem] = field(default_factory=list)

    def add(self, name: str, price: float, qty: int = 1) -> None:
        """Add an item to the cart after validating price and quantity."""
        if price < 0 or qty <= 0:
            raise ValueError("Price must be non-negative and quantity must be positive.")
        self.items.append(CartItem(name, price, qty))

    def total(self) -> float:
        """Calculate the total cost of all items in the cart."""
        return round(sum(item.price * item.qty for item in self.items), 2)


def demo() -> None:
    """Demonstrate Cart isolation, totals, and mutable default prohibition."""
    print("=== Task 10.3 Demo ===")
    cart1 = Cart()
    cart2 = Cart()
    cart1.add("Laptop", 1000.0, 1)
    cart1.add("Mouse", 25.5, 2)
    print("Cart 1:", cart1, "| Total:", cart1.total())
    print("Cart 2:", cart2, "| Total:", cart2.total())

    try:
        @dataclass
        class BrokenCart:
            items: list = []
    except ValueError as exc:
        print("Caught expected mutable default error:", exc)


def test_cart_isolation() -> None:
    """Ensure two Cart instances do not share the same underlying list."""
    cart1 = Cart()
    cart2 = Cart()

    cart1.add("Laptop", 1000.0, 1)
    assert len(cart1.items) == 1
    assert len(cart2.items) == 0
    assert cart1.items is not cart2.items


def test_mutable_default_raises_value_error() -> None:
    """Demonstrate that Python forbids mutable default lists in dataclasses."""
    with pytest.raises(ValueError, match="mutable default"):

        @dataclass
        class BrokenCart:
            items: list = []


def test_cart_total_and_invalid_inputs() -> None:
    """Test total calculation on empty/populated carts and invalid additions."""
    cart = Cart()
    assert cart.total() == 0.0

    cart.add("Book", 15.5, 2)
    cart.add("Free Sticker", 0.0, 5)
    assert cart.total() == 31.0

    with pytest.raises(ValueError):
        cart.add("Pen", -5.0, 1)
    with pytest.raises(ValueError):
        cart.add("Pen", 5.0, 0)


if __name__ == "__main__":
    demo()
