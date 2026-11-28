from functools import singledispatch
import pytest

@singledispatch
def describe(x: object) -> str:
    """Describe object by type."""
    return f"Other: {x}"

@describe.register(int)
def _(x: int) -> str: return f"Int: {x}"

@describe.register(float)
def _(x: float) -> str: return f"Float: {x}"

@describe.register(str)
def _(x: str) -> str: return f"Str: {x}"

@describe.register(list)
def _(x: list) -> str: return f"List({len(x)})"

@describe.register(dict)
def _(x: dict) -> str: return f"Dict({len(x)})"

class Calculator:
    """Polymorphic adder."""
    def add(self, *args):
        """Sum numbers or join strings."""
        if not args: return 0
        if all(isinstance(a, (int, float)) and not isinstance(a, bool) for a in args): return sum(args)
        if all(isinstance(a, str) for a in args): return "".join(args)
        raise TypeError("Mixed or unsupported types")

if __name__ == "__main__":
    print([describe(i) for i in [1, 2.5, "a", {"k": 1}, (1,)]])
    print(Calculator().add(1, 2), Calculator().add("a", "b"))

def test_describe():
    assert describe(1) == "Int: 1" and describe(1.5) == "Float: 1.5"
    assert describe("x") == "Str: x" and describe([]) == "List(0)"
    assert describe({}) == "Dict(0)" and "Other" in describe({1})

def test_calculator_normal():
    c = Calculator()
    assert c.add(2, 3) == 5 and c.add("a", "b") == "ab" and c.add() == 0

def test_calculator_invalid():
    with pytest.raises(TypeError): Calculator().add(1, "a")
