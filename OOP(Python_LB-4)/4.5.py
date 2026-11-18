import math, unittest


class Complex:
    """Complex number supporting operations with Complex and real numbers."""

    def __init__(self, re: float = 0.0, im: float = 0.0) -> None:
        if any(type(v) not in (int, float) for v in (re, im)):
            raise ValueError("Parts must be numbers.")
        self.re, self.im = float(re), float(im)

    def __str__(self) -> str: return f"{self.re:g} {'+' if self.im >= 0 else '-'} {abs(self.im):g}i"
    def __repr__(self) -> str: return f"Complex({self.re}, {self.im})"
    def __abs__(self) -> float: return math.hypot(self.re, self.im)
    def conjugate(self) -> "Complex": return Complex(self.re, -self.im)

    def _conv(self, o: object) -> "Complex | None":
        return o if isinstance(o, Complex) else (Complex(o, 0) if type(o) in (int, float) else None)

    def __add__(self, o: object) -> "Complex":
        return Complex(self.re + c.re, self.im + c.im) if (c := self._conv(o)) else NotImplemented
    def __radd__(self, o: object) -> "Complex": return self.__add__(o)

    def __sub__(self, o: object) -> "Complex":
        return Complex(self.re - c.re, self.im - c.im) if (c := self._conv(o)) else NotImplemented
    def __rsub__(self, o: object) -> "Complex":
        return Complex(c.re - self.re, c.im - self.im) if (c := self._conv(o)) else NotImplemented

    def __mul__(self, o: object) -> "Complex":
        return Complex(self.re * c.re - self.im * c.im, self.re * c.im + self.im * c.re) if (c := self._conv(o)) else NotImplemented
    def __rmul__(self, o: object) -> "Complex": return self.__mul__(o)

    def __eq__(self, o: object) -> bool:
        return math.isclose(self.re, c.re) and math.isclose(self.im, c.im) if (c := self._conv(o)) else NotImplemented


class TestComplex(unittest.TestCase):
    def test_ops(self) -> None:
        c1, c2 = Complex(3, 4), Complex(1, -2)
        self.assertEqual(c1 * c2, Complex(11, -2))
        self.assertEqual(c1 + 2, 2 + c1)
        self.assertEqual(abs(c1), 5.0)
        self.assertEqual(c1.conjugate(), Complex(3, -4))

    def test_boundary(self) -> None:
        self.assertEqual(Complex(0, 0), 0)

    def test_invalid(self) -> None:
        with self.assertRaises(ValueError): Complex("1", 2)  # type: ignore
        with self.assertRaises(TypeError): _ = Complex(1, 2) + "3"


if __name__ == "__main__":
    print(f"Complex(3, 4) + 2 = {Complex(3, 4) + 2}")
    unittest.main()
