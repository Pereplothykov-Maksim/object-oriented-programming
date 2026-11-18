import pytest


class Inventory:
    """Warehouse inventory encapsulating item quantities."""

    def __init__(self) -> None:
        """Initialize empty inventory."""
        self._items: dict[str, int] = {}

    def add(self, name: str, qty: int) -> None:
        """Add positive quantity of an item."""
        if not name.strip() or qty <= 0:
            raise ValueError("Invalid item name or quantity.")
        self._items[name] = self._items.get(name, 0) + qty

    def remove(self, name: str, qty: int) -> None:
        """Remove quantity without exceeding available stock."""
        if qty <= 0 or self._items.get(name, 0) < qty:
            raise ValueError("Insufficient stock or invalid quantity.")
        self._items[name] -= qty
        if self._items[name] == 0:
            del self._items[name]

    def quantity(self, name: str) -> int:
        """Return current quantity of item (0 if absent)."""
        return self._items.get(name, 0)

    def items(self) -> dict[str, int]:
        """Return a shallow copy of inventory dictionary."""
        return self._items.copy()


def test_inventory() -> None:
    """Test add/remove, exact removal boundary, copy safety, and errors."""
    inv = Inventory()
    inv.add("Apple", 10)
    inv.remove("Apple", 10)
    assert inv.quantity("Apple") == 0

    inv.add("Book", 5)
    copy_dict = inv.items()
    copy_dict["Book"] = 999
    assert inv.quantity("Book") == 5

    with pytest.raises(ValueError):
        inv.remove("Book", 6)
    with pytest.raises(ValueError):
        inv.add("", 5)


if __name__ == "__main__":
    inv = Inventory()
    inv.add("Laptop", 3)
    inv.remove("Laptop", 1)
    print("Inventory items:", inv.items())
    test_inventory()
