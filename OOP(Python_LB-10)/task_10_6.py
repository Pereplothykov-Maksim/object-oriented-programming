from bisect import bisect_left, insort
from collections.abc import Iterable, Iterator
from typing import Generic, TypeVar, overload
import pytest

T = TypeVar("T")


class SortedList(Generic[T]):
    """Collection that maintains its elements in ascending sorted order."""

    def __init__(self, items: Iterable[T] = ()) -> None:
        self._items: list[T] = sorted(items)

    def add(self, value: T) -> None:
        """Insert a value while preserving sorted order."""
        insort(self._items, value)

    def remove(self, value: T) -> None:
        """Remove one occurrence of value or raise ValueError if absent."""
        idx = bisect_left(self._items, value)
        if idx < len(self._items) and self._items[idx] == value:
            self._items.pop(idx)
        else:
            raise ValueError(f"{value!r} not in SortedList")

    def __contains__(self, value: object) -> bool:
        """Check membership in O(log n) time using binary search."""
        try:
            idx = bisect_left(self._items, value)  # type: ignore[arg-type]
        except TypeError:
            return False
        return idx < len(self._items) and self._items[idx] == value

    def __len__(self) -> int:
        """Return the number of elements."""
        return len(self._items)

    @overload
    def __getitem__(self, index: int) -> T: ...

    @overload
    def __getitem__(self, index: slice) -> list[T]: ...

    def __getitem__(self, index: int | slice) -> T | list[T]:
        """Support indexing and slicing."""
        return self._items[index]

    def __iter__(self) -> Iterator[T]:
        """Iterate over elements in sorted order."""
        return iter(self._items)

    def __repr__(self) -> str:
        """Return a developer-friendly string representation."""
        return f"SortedList({self._items!r})"


def demo() -> None:
    """Demonstrate SortedList operations."""
    print("=== Task 10.6 Demo ===")
    sl = SortedList([5, 1, 8, 3])
    print("Initial:", sl)
    sl.add(4)
    print("After add(4):", sl)
    sl.remove(3)
    print("After remove(3):", sl)
    print("4 in sl:", 4 in sl, "| 99 in sl:", 99 in sl)
    print("Slice [1:3]:", sl[1:3], "| Length:", len(sl))


def test_sorted_list_operations() -> None:
    """Test initialization, add, membership, indexing, and repr."""
    sl = SortedList([5, 1, 3])
    sl.add(2)
    sl.add(3)

    assert list(sl) == [1, 2, 3, 3, 5]
    assert len(sl) == 5
    assert 3 in sl
    assert 4 not in sl
    assert sl[0] == 1
    assert sl[1:4] == [2, 3, 3]
    assert repr(sl) == "SortedList([1, 2, 3, 3, 5])"


def test_sorted_list_remove() -> None:
    """Test removing existing and missing elements."""
    sl = SortedList([10, 20, 20, 30])
    sl.remove(20)
    assert list(sl) == [10, 20, 30]

    with pytest.raises(ValueError):
        sl.remove(99)


def test_sorted_list_empty_and_incompatible_types() -> None:
    """Test empty SortedList and incompatible membership check."""
    empty: SortedList[int] = SortedList()
    assert len(empty) == 0
    assert 1 not in empty
    assert "text" not in empty  # type: ignore[operator]
    with pytest.raises(ValueError):
        empty.remove(1)


if __name__ == "__main__":
    demo()
