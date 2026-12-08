from collections.abc import Iterable, Iterator, Sequence
from typing import TypeVar
import pytest

T = TypeVar("T")


def chunks(seq: Sequence[T], n: int) -> Iterator[Sequence[T]]:
    """Lazily split a sequence into non-overlapping chunks of size n."""
    if n <= 0:
        raise ValueError("Chunk size n must be positive.")
    for i in range(0, len(seq), n):
        yield seq[i : i + n]


def windows(seq: Sequence[T], k: int) -> Iterator[Sequence[T]]:
    """Lazily yield sliding windows of size k from a sequence."""
    if k <= 0:
        raise ValueError("Window size k must be positive.")
    for i in range(len(seq) - k + 1):
        yield seq[i : i + k]


def take(iterable: Iterable[T], n: int) -> Iterator[T]:
    """Lazily yield the first n elements from any iterable."""
    if n < 0:
        raise ValueError("Count n must be non-negative.")
    if n == 0:
        return
    iterator = iter(iterable)
    for _ in range(n):
        try:
            yield next(iterator)
        except StopIteration:
            return


def primes() -> Iterator[int]:
    """Infinite generator yielding prime numbers lazily."""
    yield 2
    candidate = 3
    found: list[int] = [2]
    while True:
        is_prime = True
        for p in found:
            if p * p > candidate:
                break
            if candidate % p == 0:
                is_prime = False
                break
        if is_prime:
            found.append(candidate)
            yield candidate
        candidate += 2


def demo() -> None:
    """Demonstrate chunks, windows, take, infinite primes, and lazy evaluation."""
    print("=== Task 10.5 Demo ===")
    print("Chunks of [1..5] size 2:", list(chunks([1, 2, 3, 4, 5], 2)))
    print("Windows of 'ABCD' size 3:", list(windows("ABCD", 3)))
    print("First 10 primes:", list(take(primes(), 10)))

    evaluated: list[int] = []

    def spy_gen() -> Iterator[int]:
        for x in range(100):
            evaluated.append(x)
            yield x

    lazy_stream = take(spy_gen(), 3)
    print("Evaluated before iteration:", evaluated)
    print("Consumed 3 items:", list(lazy_stream))
    print("Evaluated after consuming 3 items:", evaluated)


def test_generators_standard_cases() -> None:
    """Test chunks, windows, take, and primes on normal inputs."""
    assert list(chunks([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
    assert list(windows("ABCD", 3)) == ["ABC", "BCD"]
    assert list(take(primes(), 6)) == [2, 3, 5, 7, 11, 13]


def test_laziness() -> None:
    """Prove generators do not compute anything until iterated."""
    evaluated = []

    def tracked_source() -> Iterator[int]:
        for x in range(10):
            evaluated.append(x)
            yield x

    gen = take(tracked_source(), 3)
    assert evaluated == []

    assert next(gen) == 0
    assert evaluated == [0]

    assert list(gen) == [1, 2]
    assert evaluated == [0, 1, 2]


def test_boundary_and_invalid_inputs() -> None:
    """Test empty inputs, oversized windows, and invalid parameters."""
    assert list(chunks([], 3)) == []
    assert list(windows([1, 2], 5)) == []
    assert list(take(primes(), 0)) == []

    with pytest.raises(ValueError):
        list(chunks([1, 2], 0))
    with pytest.raises(ValueError):
        list(windows([1, 2], -1))
    with pytest.raises(ValueError):
        list(take([1, 2], -2))


if __name__ == "__main__":
    demo()
