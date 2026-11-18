from typing import Any, Iterator
import unittest


class Bag:
    """Multiset container mapping elements to non-negative integer counts."""

    def __init__(self, items: list[Any] | None = None) -> None:
        """Initialize Bag optionally from an iterable of hashable items."""
        self._counts: dict[Any, int] = {}
        if items is not None:
            if not isinstance(items, (list, tuple, set)):
                raise ValueError("Items must be a list, tuple, or set.")
            for item in items:
                self[item] = self[item] + 1

    def __str__(self) -> str:
        """Return readable Bag string."""
        return f"Bag({self._counts})"

    def __repr__(self) -> str:
        """Return unambiguous representation."""
        return f"Bag({list(self)!r})"

    def __getitem__(self, item: Any) -> int:
        """Return count of item (0 if absent)."""
        return self._counts.get(item, 0)

    def __setitem__(self, item: Any, count: int) -> None:
        """Set count of item (must be >= 0; 0 removes item)."""
        if not isinstance(count, int) or isinstance(count, bool) or count < 0:
            raise ValueError("Count must be a non-negative integer.")
        if count == 0:
            self._counts.pop(item, None)
        else:
            self._counts[item] = count

    def __len__(self) -> int:
        """Return total number of elements including duplicates."""
        return sum(self._counts.values())

    def __contains__(self, item: object) -> bool:
        """Check if item has count > 0."""
        return item in self._counts

    def __add__(self, other: object) -> "Bag":
        """Merge two Bags into a new Bag."""
        if not isinstance(other, Bag):
            return NotImplemented
        res = Bag()
        for k in set(self._counts) | set(other._counts):
            res[k] = self[k] + other[k]
        return res

    def __eq__(self, other: object) -> bool:
        """Check equality of element counts."""
        if not isinstance(other, Bag):
            return NotImplemented
        return self._counts == other._counts

    def __iter__(self) -> Iterator[Any]:
        """Yield each element repeated according to its count."""
        for item, count in self._counts.items():
            for _ in range(count):
                yield item


class TestBag(unittest.TestCase):
    """Unit tests for Bag."""

    def test_multiset_ops(self) -> None:
        """Test indexing, len, in, iteration with repeats, and + merge."""
        b1 = Bag(["a", "b", "a"])
        b2 = Bag(["a", "c"])
        self.assertEqual(b1["a"], 2)
        self.assertEqual(b1["missing"], 0)
        self.assertIn("b", b1)
        merged = b1 + b2
        self.assertEqual(len(merged), 5)
        self.assertEqual(sorted(merged), ["a", "a", "a", "b", "c"])

    def test_zero_removal_boundary(self) -> None:
        """Test setting count to 0 removes key from Bag."""
        b = Bag(["x"])
        b["x"] = 0
        self.assertNotIn("x", b)
        self.assertEqual(len(b), 0)

    def test_invalid_count(self) -> None:
        """Test ValueError when setting negative count."""
        b = Bag()
        with self.assertRaises(ValueError):
            b["a"] = -1


if __name__ == "__main__":
    bag = Bag(["apple", "banana", "apple"])
    bag["orange"] = 2
    print(f"{bag}, total len: {len(bag)}, items: {list(bag)}")
    unittest.main()
