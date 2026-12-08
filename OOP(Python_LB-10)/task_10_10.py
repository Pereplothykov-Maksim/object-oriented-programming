from collections.abc import Iterator, MutableMapping
import pytest


class Inventory(MutableMapping[str, int]):
    """Dictionary-like mapping of SKU strings to non-negative integer quantities."""

    def __init__(self, initial: dict[str, int] | None = None) -> None:
        self._stock: dict[str, int] = {}
        if initial:
            self.update(initial)

    @staticmethod
    def _validate(sku: str, qty: int) -> None:
        """Ensure SKU is non-empty and quantity is a non-negative integer."""
        if not isinstance(sku, str) or not sku.strip():
            raise ValueError("SKU must be a non-empty string.")
        if isinstance(qty, bool) or not isinstance(qty, int) or qty < 0:
            raise ValueError("Quantity must be a non-negative integer.")

    def __getitem__(self, sku: str) -> int:
        """Retrieve quantity for the given SKU."""
        return self._stock[sku]

    def __setitem__(self, sku: str, qty: int) -> None:
        """Set validated quantity for the given SKU."""
        self._validate(sku, qty)
        self._stock[sku] = qty

    def __delitem__(self, sku: str) -> None:
        """Remove SKU from inventory."""
        del self._stock[sku]

    def __iter__(self) -> Iterator[str]:
        """Iterate over SKUs."""
        return iter(self._stock)

    def __len__(self) -> int:
        """Return number of distinct SKUs."""
        return len(self._stock)

    def total(self) -> int:
        """Return total count of all items across all SKUs."""
        return sum(self._stock.values())


def demo() -> None:
    """Demonstrate Inventory MutableMapping features and validation."""
    print("=== Task 10.10 Demo ===")
    inv = Inventory({"LAPTOP-01": 10, "MOUSE-02": 25})
    inv.update({"KEYBOARD-03": 15, "MOUSE-02": 30})
    print("Inventory items:", list(inv.items()))
    print("Total units in stock:", inv.total())
    print("get('UNKNOWN', 0):", inv.get("UNKNOWN", 0))
    print("pop('LAPTOP-01'):", inv.pop("LAPTOP-01"))
    print("Equals plain dict:", inv == {"MOUSE-02": 30, "KEYBOARD-03": 15})


def test_inventory_core_and_total() -> None:
    """Test item assignment, deletion, zero boundary, and total()."""
    inv = Inventory({"SKU-1": 10, "SKU-2": 0})
    inv["SKU-3"] = 5

    assert len(inv) == 3
    assert inv["SKU-1"] == 10
    assert inv.total() == 15

    del inv["SKU-2"]
    assert "SKU-2" not in inv
    assert len(inv) == 2


def test_free_mutable_mapping_methods() -> None:
    """Verify get, pop, update, items, and equality work out of the box."""
    inv1 = Inventory({"A": 2, "B": 3})
    inv1.update({"B": 5, "C": 1})

    assert inv1.get("MISSING", 0) == 0
    assert inv1.pop("C") == 1
    assert list(inv1.items()) == [("A", 2), ("B", 5)]

    inv2 = Inventory({"A": 2, "B": 5})
    assert inv1 == inv2
    assert inv1 == {"A": 2, "B": 5}


def test_inventory_validation_errors() -> None:
    """Test rejection of negative, float, boolean quantities, and empty SKUs."""
    inv = Inventory()

    with pytest.raises(ValueError):
        inv["SKU-1"] = -1
    with pytest.raises(ValueError):
        inv["SKU-1"] = 2.5  # type: ignore[assignment]
    with pytest.raises(ValueError):
        inv["SKU-1"] = True
    with pytest.raises(ValueError):
        inv[""] = 5


if __name__ == "__main__":
    demo()
