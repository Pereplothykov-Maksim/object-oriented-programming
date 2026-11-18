import unittest


class Matrix:
    """2D numeric matrix."""

    def __init__(self, rows: list[list[float]]) -> None:
        if not rows or not rows[0] or any(len(r) != len(rows[0]) or any(type(x) not in (int, float) for x in r) for r in rows):
            raise ValueError("Invalid matrix dimensions or element types.")
        self._d = [[float(x) for x in r] for r in rows]
        self.r, self.c = len(rows), len(rows[0])

    def __str__(self) -> str: return "\n".join(" ".join(f"{x:g}" for x in r) for r in self._d)
    def __repr__(self) -> str: return f"Matrix({self._d})"
    def __getitem__(self, idx: tuple[int, int]) -> float: return self._d[idx[0]][idx[1]]

    def __add__(self, o: object) -> "Matrix":
        if not isinstance(o, Matrix): return NotImplemented
        if (self.r, self.c) != (o.r, o.c): raise ValueError("Dimension mismatch.")
        return Matrix([[self[i, j] + o[i, j] for j in range(self.c)] for i in range(self.r)])

    def __mul__(self, o: object) -> "Matrix":
        if type(o) in (int, float): return Matrix([[x * o for x in r] for r in self._d])
        if isinstance(o, Matrix):
            if self.c != o.r: raise ValueError("Incompatible dimensions.")
            return Matrix([[sum(self[i, k] * o[k, j] for k in range(self.c)) for j in range(o.c)] for i in range(self.r)])
        return NotImplemented

    def __rmul__(self, s: object) -> "Matrix":
        return self.__mul__(s) if type(s) in (int, float) else NotImplemented

    def __eq__(self, o: object) -> bool: return self._d == o._d if isinstance(o, Matrix) else NotImplemented


class TestMatrix(unittest.TestCase):
    def test_ops(self) -> None:
        a = Matrix([[1, 2], [3, 4]])
        b = Matrix([[5, 6], [7, 8]])
        self.assertEqual(a[0, 1], 2.0)
        self.assertEqual(a + b, Matrix([[6, 8], [10, 12]]))
        self.assertEqual(2 * a, Matrix([[2, 4], [6, 8]]))
        self.assertEqual(a * b, Matrix([[19, 22], [43, 50]]))

    def test_boundary(self) -> None:
        self.assertEqual(Matrix([[3]]) * Matrix([[4]]), Matrix([[12]]))

    def test_invalid(self) -> None:
        with self.assertRaises(ValueError): Matrix([[1, 2], [3]])
        with self.assertRaises(ValueError): _ = Matrix([[1]]) + Matrix([[1, 2]])


if __name__ == "__main__":
    print(f"Matrix:\n{Matrix([[1, 2], [3, 4]]) * 2}")
    unittest.main()
