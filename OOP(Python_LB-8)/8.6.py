import pytest


class Stack:
    """LIFO stack implemented via composition and delegation (wraps a private list)."""

    def __init__(self):
        self._items: list[object] = []

    def push(self, item: object) -> None:
        self._items.append(item)

    def pop(self) -> object:
        if not self._items:
            raise IndexError("Pop from empty stack")
        return self._items.pop()

    def peek(self) -> object:
        if not self._items:
            raise IndexError("Peek from empty stack")
        return self._items[-1]

    def size(self) -> int:
        return len(self._items)


if __name__ == "__main__":
    s = Stack()
    s.push("first")
    s.push("second")
    print("Top element:", s.peek(), "| Size:", s.size())
    print("Popped:", s.pop(), "| New size:", s.size())


def test_stack_normal():
    s = Stack()
    s.push(1)
    s.push(2)
    assert s.peek() == 2 and s.size() == 2
    assert s.pop() == 2 and s.size() == 1


def test_stack_empty():
    s = Stack()
    assert s.size() == 0
    with pytest.raises(IndexError):
        s.pop()
    with pytest.raises(IndexError):
        s.peek()


def test_stack_no_list_methods():
    s = Stack()
    assert not hasattr(s, "append")
    assert not hasattr(s, "insert")
    assert not hasattr(s, "sort")
