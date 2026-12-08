from collections.abc import Iterator
from dataclasses import dataclass
from typing import Generic, Optional, TypeVar
import pytest

T = TypeVar("T")


@dataclass
class _Node(Generic[T]):
    """Internal node for the Binary Search Tree."""

    value: T
    left: Optional["_Node[T]"] = None
    right: Optional["_Node[T]"] = None


class BST(Generic[T]):
    """Binary Search Tree supporting insertion, search, bounds, and in-order traversal."""

    def __init__(self) -> None:
        self._root: Optional[_Node[T]] = None
        self._size: int = 0

    def insert(self, value: T) -> None:
        """Insert a value into the BST (ignores duplicates)."""
        if self._root is None:
            self._root = _Node(value)
            self._size += 1
            return

        curr = self._root
        while True:
            if value < curr.value:  # type: ignore[operator]
                if curr.left is None:
                    curr.left = _Node(value)
                    self._size += 1
                    return
                curr = curr.left
            elif value > curr.value:  # type: ignore[operator]
                if curr.right is None:
                    curr.right = _Node(value)
                    self._size += 1
                    return
                curr = curr.right
            else:
                return

    def __contains__(self, value: object) -> bool:
        """Return True if value exists in the BST."""
        curr = self._root
        while curr is not None:
            try:
                if value == curr.value:
                    return True
                if value < curr.value:  # type: ignore[operator]
                    curr = curr.left
                else:
                    curr = curr.right
            except TypeError:
                return False
        return False

    def __len__(self) -> int:
        """Return total number of nodes in the BST."""
        return self._size

    def height(self) -> int:
        """Return the height of the tree (0 for empty tree)."""

        def _node_height(node: Optional[_Node[T]]) -> int:
            if node is None:
                return 0
            return 1 + max(_node_height(node.left), _node_height(node.right))

        return _node_height(self._root)

    def __iter__(self) -> Iterator[T]:
        """Yield elements in sorted in-order sequence using yield from."""

        def _inorder(node: Optional[_Node[T]]) -> Iterator[T]:
            if node is not None:
                yield from _inorder(node.left)
                yield node.value
                yield from _inorder(node.right)

        return _inorder(self._root)

    def min(self) -> T:
        """Return the minimum element in the BST."""
        if self._root is None:
            raise ValueError("BST is empty.")
        curr = self._root
        while curr.left is not None:
            curr = curr.left
        return curr.value

    def max(self) -> T:
        """Return the maximum element in the BST."""
        if self._root is None:
            raise ValueError("BST is empty.")
        curr = self._root
        while curr.right is not None:
            curr = curr.right
        return curr.value


def demo() -> None:
    """Demonstrate Binary Search Tree insertion, traversal, and metrics."""
    print("=== Task 10.7 Demo ===")
    tree = BST[int]()
    for val in [10, 5, 15, 2, 7, 15]:
        tree.insert(val)
    print("In-order traversal:", list(tree))
    print("Length:", len(tree), "| Height:", tree.height())
    print("Min:", tree.min(), "| Max:", tree.max())
    print("7 in tree:", 7 in tree, "| 99 in tree:", 99 in tree)


def test_bst_insert_traversal_and_bounds() -> None:
    """Test insertion, in-order traversal, min, max, and height."""
    tree = BST[int]()
    for val in [10, 5, 15, 2, 7, 15]:
        tree.insert(val)

    assert len(tree) == 5
    assert list(tree) == [2, 5, 7, 10, 15]
    assert tree.min() == 2
    assert tree.max() == 15
    assert tree.height() == 3


def test_bst_membership() -> None:
    """Test 'in' operator on existing, missing, and incompatible items."""
    tree = BST[str]()
    for word in ["mango", "apple", "pear"]:
        tree.insert(word)

    assert "apple" in tree
    assert "banana" not in tree
    assert 123 not in tree  # type: ignore[operator]


def test_bst_empty_edge_cases() -> None:
    """Test empty BST length, height, iteration, and ValueError on min/max."""
    empty = BST[int]()
    assert len(empty) == 0
    assert empty.height() == 0
    assert list(empty) == []

    with pytest.raises(ValueError):
        empty.min()
    with pytest.raises(ValueError):
        empty.max()


if __name__ == "__main__":
    demo()
