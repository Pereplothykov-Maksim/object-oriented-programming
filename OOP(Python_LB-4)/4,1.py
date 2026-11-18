import math, unittest


class Vector:
    """2D vector with arithmetic operations and dot product."""

    def __init__(self, x: float, y: float) -> None:
        if any(type(v) not in (int, float) for v in (x, y)):
            raise ValueError("Coordinates must be numbers.")
        self.x, self.y = float(x), float(y)

    def __str__(self) -> str: return f"({self.x}, {self.y})"
    def __repr__(self) -> str: return f"Vector({self.x}, {self.y})"
    def __neg__(self) -> "Vector": return Vector(-self.x, -self.y)
    def __abs__(self) -> float: return math.hypot(self.x, self.y)

    def __add__(self, o: object) -> "Vector":
        return Vector(self.x + o.x, self.y + o.y) if isinstance(o, Vector) else NotImplemented

    def __sub__(self, o: object) -> "Vector":
        return Vector(self.x - o.x, self.y - o.y) if isinstance(o, Vector) else NotImplemented

    def __mul__(self, s: object) -> "Vector":
        return Vector(self.x * s, self.y * s) if type(s) in (int, float) else NotImplemented

    def __rmul__(self, s: object) -> "Vector": return self.__mul__(s)

    def __eq__(self, o: object) -> bool:
        return math.isclose(self.x, o.x) and math.isclose(self.y, o.y) if isinstance(o, Vector) else NotImplemented

    def dot(self, o: "Vector") -> float:
        if not isinstance(o, Vector): raise ValueError("Expected Vector.")
        return self.x * o.x + self.y * o.y


class TestVector(unittest.TestCase):
    def test_ops(self) -> None:
        v1, v2 = Vector(3, 4), Vector(1, 2)
        self.assertEqual(v1 + v2, Vector(4, 6))
        self.assertEqual(2 * v1, v1 * 2)
        self.assertEqual(-v1, Vector(-3, -4))
        self.assertEqual(v1.dot(v2), 11.0)

    def test_boundary(self) -> None:
        self.assertEqual(abs(Vector(0, 0)), 0.0)
        self.assertEqual(abs(Vector(3, 4)), 5.0)

    def test_invalid(self) -> None:
        with self.assertRaises(ValueError): Vector("a", 1)  # type: ignore
        with self.assertRaises(TypeError): _ = Vector(1, 2) + 5


if __name__ == "__main__":
    print(f"2 * Vector(3, 4) = {2 * Vector(3, 4)}")
    unittest.main()
