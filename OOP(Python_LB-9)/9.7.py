from functools import wraps
from typing import Callable
import math
import pytest


class ContractError(Exception):
    """Raised when a precondition or postcondition is violated."""

    def __init__(self, kind: str, message: str):
        self.kind = kind
        self.message = message
        super().__init__(f"{kind} failed: {message}")


def requires(pred: Callable[..., bool], msg: str):
    """Decorator checking function preconditions."""

    def decorator(fn: Callable):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if not pred(*args, **kwargs):
                raise ContractError("Precondition", msg)
            return fn(*args, **kwargs)

        return wrapper

    return decorator


def ensures(pred: Callable[[object], bool], msg: str):
    """Decorator checking function postconditions on return value."""

    def decorator(fn: Callable):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            result = fn(*args, **kwargs)
            if not pred(result):
                raise ContractError("Postcondition", msg)
            return result

        return wrapper

    return decorator


def isqrt(n: int) -> int:
    """Compute integer square root with pre- and post-conditions."""

    @requires(lambda x: isinstance(x, int) and x >= 0, "n must be >= 0")
    @ensures(lambda r: isinstance(r, int) and r * r <= n < (r + 1) * (r + 1), "invalid sqrt bounds")
    def _calc(x: int) -> int:
        return math.isqrt(x)

    return _calc(n)


class Stack:
    """Stack enforcing non-empty precondition on pop."""

    def __init__(self):
        self._items: list[object] = []

    def push(self, item: object) -> None:
        self._items.append(item)

    @requires(lambda self: len(self._items) > 0, "cannot pop from empty stack")
    def pop(self) -> object:
        return self._items.pop()

    def size(self) -> int:
        return len(self._items)


if __name__ == "__main__":
    print("isqrt(26) =", isqrt(26))
    st = Stack()
    st.push("item")
    print("Popped:", st.pop())


def test_isqrt_normal_and_zero():
    assert isqrt(0) == 0
    assert isqrt(16) == 4
    assert isqrt(20) == 4


def test_isqrt_precondition_error():
    with pytest.raises(ContractError) as exc:
        isqrt(-4)
    assert exc.value.kind == "Precondition"


def test_stack_contract():
    s = Stack()
    with pytest.raises(ContractError):
        s.pop()
    s.push(10)
    assert s.pop() == 10
