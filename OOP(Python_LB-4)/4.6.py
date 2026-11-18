import unittest


class Polynomial:
    """Polynomial defined by coefficients from a0 upward."""

    def __init__(self, coeffs: list[float]) -> None:
        if not coeffs or any(type(c) not in (int, float) for c in coeffs):
            raise ValueError("Invalid coefficients.")
        c = [float(x) for x in coeffs]
        while len(c) > 1 and c[-1] == 0:
            c.pop()
        self._c = c

    @property
    def degree(self) -> int:
        return len(self._c) - 1

    def __str__(self) -> str:
        terms = [
            (f"{c:g}" if i == 0 else f"{'' if abs(c) == 1 else f'{abs(c):g}'}x{'' if i == 1 else f'^{i}'}")
            for i, c in enumerate(self._c) if c != 0 or len(self._c) == 1
        ]
        res = ""
        for idx, (i, c) in enumerate([(i, c) for i, c in enumerate(self._c) if c != 0 or len(self._c) == 1]):
            res += (f"-{terms[idx]}" if c < 0 else terms[idx]) if idx == 0 else (f" - {terms[idx]}" if c < 0 else f" + {terms[idx]}")
        return res

    def __repr__(self) -> str:
        return f"Polynomial({self._c})"

    def __call__(self, x: float) -> float:
        return sum(c * (x ** i) for i, c in enumerate(self._c))

    def __add__(self, o: object) -> "Polynomial":
        if not isinstance(o, Polynomial):
            return NotImplemented
        n = max(len(self._c), len(o._c))
        return Polynomial([(self._c[i] if i < len(self._c) else 0) + (o._c[i] if i < len(o._c) else 0) for i in range(n)])

    def __mul__(self, o: object) -> "Polynomial":
        if not isinstance(o, Polynomial):
            return NotImplemented
        res = [0.0] * (len(self._c) + len(o._c) - 1)
        for i, a in enumerate(self._c):
            for j, b in enumerate(o._c):
                res[i + j] += a * b
        return Polynomial(res)

    def __eq__(self, o: object) -> bool:
        return self._c == o._c if isinstance(o, Polynomial) else NotImplemented


class TestPolynomial(unittest.TestCase):
    def test_ops(self) -> None:
        p1 = Polynomial(list((1, 0, 2)))  # 1 + 2x^2
        p2 = Polynomial(list((2, 1)))     # 2 + x
        self.assertEqual(str(p1), "1 + 2x^2")
        self.assertEqual(p1(3), 19.0)
        self.assertEqual(p1 + p2, Polynomial(list((3, 1, 2))))
        self.assertEqual(p1 * p2, Polynomial(list((2, 1, 4, 2))))

    def test_boundary(self) -> None:
        z = Polynomial(list((0, 0)))
        self.assertEqual((str(z), z.degree), ("0", 0))

    def test_invalid(self) -> None:
        with self.assertRaises(ValueError):
            Polynomial([])


if __name__ == "__main__":
    p = Polynomial(list((1, 0, 2)))
    print(f"P(x) = {p}, P(2) = {p(2)}")
    unittest.main()
