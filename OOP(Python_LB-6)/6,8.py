from typing import TypeVar, Callable, Optional, Generic
from typing import TypeVar, Callable, Optional, Generic
import pytest

T = TypeVar("T")

def largest(items: list[T], key: Optional[Callable[[T], object]] = None) -> T:
    """Return max item with optional key."""
    if not items: raise ValueError("Empty list")
    return max(items, key=key) if key else max(items)

class Box:
    """Comparable box."""
    def __init__(self, v: int): self.v = v
    def __lt__(self, other: "Box") -> bool: return self.v < other.v
    def __eq__(self, other: object) -> bool: return isinstance(other, Box) and self.v == other.v

class TypedList(list, Generic[T]):
    """Type-restricted list."""
    def __init__(self, elem_type: type[T]):
        super().__init__()
        self.elem_type = elem_type
    def _check(self, item: object) -> None:
        if type(item) is not self.elem_type: raise TypeError("Wrong type")
    def append(self, item: T) -> None: self._check(item); super().append(item)
    def insert(self, i: int, item: T) -> None: self._check(item); super().insert(i, item)
    def extend(self, iterable) -> None:
        for item in iterable: self.append(item)

if __name__ == "__main__":
    print(largest([1, 5, 3]), largest(["a", "bb"], key=len), largest([Box(1), Box(5)]).v)
    tl = TypedList(int); tl.append(10); print(tl)

def test_largest_normal():
    assert largest([1, 5, 3]) == 5
    assert largest(["a", "bbb"], key=len) == "bbb"
    assert largest([Box(1), Box(2)]) == Box(2)

def test_largest_empty():
    with pytest.raises(ValueError): largest([])

def test_typed_list():
    tl = TypedList(str); tl.append("ok")
    assert tl == ["ok"]
    with pytest.raises(TypeError): tl.append(1)  # type: ignore
