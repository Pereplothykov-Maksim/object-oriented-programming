from functools import total_ordering
import math, unittest


@total_ordering
class Fraction:
    """Reduced rational number."""

    def __init__(self, num: int, den: int = 1) -> None:
        if type(num) is not int or type(den) is not int or den == 0:
            raise ValueError("Invalid numerator or zero denominator.")
        if den < 0: num, den = -num, -den
        g = math.gcd(abs(num), den)
        self.num, self.den = num // g, den // g

    def __str__(self) -> str: return f"{self.num}/{self.den}" if self.den != 1 else str(self.num)
    def __repr__(self) -> str: return f"Fraction({self.num}, {self.den})"
    def __float__(self) -> float: return self.num / self.den

    def __add__(self, o: object) -> "Fraction":
        return Fraction(self.num * o.den + o.num * self.den, self.den * o.den) if isinstance(o, Fraction) else NotImplemented

    def __sub__(self, o: object) -> "Fraction":
        return Fraction(self.num * o.den - o.num * self.den, self.den * o.den) if isinstance(o, Fraction) else NotImplemented

    def __mul__(self, o: object) -> "Fraction":
        return Fraction(self.num * o.num, self.den * o.den) if isinstance(o, Fraction) else NotImplemented

    def __truediv__(self, o: object) -> "Fraction":
        if not isinstance(o, Fraction): return NotImplemented
        if o.num == 0: raise ValueError("Division by zero.")
        return Fraction(self.num * o.den, self.den * o.num)

    def __eq__(self, o: object) -> bool:
        return (self.num, self.den) == (o.num, o.den) if isinstance(o, Fraction) else NotImplemented

    def __lt__(self, o: object) -> bool:
        return self.num * o.den < o.num * self.den if isinstance(o, Fraction) else NotImplemented


class TestFraction(unittest.TestCase):
    def test_ops(self) -> None:
        a, b = Fraction(2, 4), Fraction(1, 3)
        self.assertEqual(str(a), "1/2")
        self.assertEqual(a + b, Fraction(5, 6))
        self.assertEqual(a / b, Fraction(3, 2))

    def test_boundary(self) -> None:
        self.assertEqual(Fraction(0, -5), Fraction(0))
        self.assertTrue(Fraction(1, 3) <= Fraction(1, 2) < Fraction(2, 3))
        self.assertEqual(float(Fraction(1, 4)), 0.25)

    def test_invalid(self) -> None:
        with self.assertRaises(ValueError): Fraction(1, 0)
        with self.assertRaises(ValueError): _ = Fraction(1, 2) / Fraction(0)


if __name__ == "__main__":
    print(f"Fraction(6, 8) + Fraction(1, 4) = {Fraction(6, 8) + Fraction(1, 4)}")
    unittest.main()
