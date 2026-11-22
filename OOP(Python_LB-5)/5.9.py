import pytest

class Stack:
    """Basic LIFO stack."""
    def __init__(self): self._items: list = []
    def push(self, item) -> None: self._items.append(item)
    def pop(self):
        if not self._items: raise IndexError("Empty stack")
        return self._items.pop()
    def __len__(self) -> int: return len(self._items)

class LimitedStack(Stack):
    """Stack with maximum capacity."""
    def __init__(self, max_size: int):
        super().__init__()
        if max_size <= 0: raise ValueError("Max size must be > 0")
        self.max_size = max_size
    def push(self, item) -> None:
        if len(self) >= self.max_size: raise OverflowError("Stack overflow")
        super().push(item)

class CountingStack(Stack):
    """Stack that counts total push operations."""
    def __init__(self):
        super().__init__()
        self.push_count = 0
    def push(self, item) -> None:
        super().push(item)
        self.push_count += 1

if __name__ == "__main__":
    cs = CountingStack()
    cs.push(10); cs.push(20); cs.pop()
    print("Count:", cs.push_count, "Current len:", len(cs))

def test_5_9():
    ls, cs = LimitedStack(1), CountingStack()
    assert isinstance(ls, Stack) and isinstance(cs, Stack)
    ls.push("a")
    with pytest.raises(OverflowError): ls.push("b")
    cs.push(1); cs.pop()
    assert cs.push_count == 1 and len(cs) == 0
