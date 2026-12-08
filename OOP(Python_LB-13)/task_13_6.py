from abc import ABC, abstractmethod
from collections.abc import Sequence
from typing import TypeVar
import pytest

T = TypeVar("T")


class SortStrategy(ABC):
    """Strategy pattern interface for sorting algorithms."""

    @abstractmethod
    def sort(self, data: Sequence[T]) -> list[T]: ...


class BubbleSort(SortStrategy):
    """Bubble sort strategy."""

    def sort(self, data: Sequence[T]) -> list[T]:
        arr = list(data)
        n = len(arr)
        for i in range(n):
            for j in range(n - i - 1):
                if arr[j] > arr[j + 1]:  # type: ignore[operator]
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr


class InsertionSort(SortStrategy):
    """Insertion sort strategy."""

    def sort(self, data: Sequence[T]) -> list[T]:
        arr = list(data)
        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0 and arr[j] > key:  # type: ignore[operator]
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = key
        return arr


class MergeSort(SortStrategy):
    """Merge sort strategy."""

    def sort(self, data: Sequence[T]) -> list[T]:
        arr = list(data)
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left, right = self.sort(arr[:mid]), self.sort(arr[mid:])
        res: list[T] = []
        i = j = 0
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:  # type: ignore[operator]
                res.append(left[i])
                i += 1
            else:
                res.append(right[j])
                j += 1
        return res + left[i:] + right[j:]


class Sorter:
    """Context delegating sorting to an interchangeable SortStrategy."""

    def __init__(self, strategy: SortStrategy) -> None:
        self.strategy = strategy

    def run(self, data: Sequence[T]) -> list[T]:
        return self.strategy.sort(data)


def test_runtime_strategy_swap() -> None:
    s = Sorter(BubbleSort())
    assert s.run([3, 1, 2]) == [1, 2, 3]
    s.strategy = InsertionSort()
    assert s.run([5, 2, 4]) == [2, 4, 5]
    s.strategy = MergeSort()
    assert s.run([9, 1, 6, 3]) == [1, 3, 6, 9]


def test_extension_counting_strategy() -> None:
    class CountingBubbleSort(BubbleSort):
        def __init__(self) -> None:
            self.comparisons = 0

        def sort(self, data: Sequence[T]) -> list[T]:
            arr = list(data)
            for i in range(len(arr)):
                for j in range(len(arr) - i - 1):
                    self.comparisons += 1
                    if arr[j] > arr[j + 1]:  # type: ignore[operator]
                        arr[j], arr[j + 1] = arr[j + 1], arr[j]
            return arr

    counter = CountingBubbleSort()
    assert Sorter(counter).run([3, 2, 1]) == [1, 2, 3]
    assert counter.comparisons == 3


def test_empty_and_single() -> None:
    for st in (BubbleSort(), InsertionSort(), MergeSort()):
        s = Sorter(st)
        assert s.run([]) == []
        assert s.run([7]) == [7]


if __name__ == "__main__":
    sorter = Sorter(MergeSort())
    print("Sorted:", sorter.run([4, 1, 7, 2]))
