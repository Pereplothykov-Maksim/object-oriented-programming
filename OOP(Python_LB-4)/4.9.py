from functools import total_ordering
import unittest


@total_ordering
class Money:
    """Monetary value stored in integer minor units (kopecks/cents) with currency."""

    def __init__(self, kopecks: int, currency: str) -> None:
        """Initialize Money with integer kopecks and 3-letter currency code."""
        if not isinstance(kopecks, int) or isinstance(kopecks, bool):
            raise ValueError("Amount must be an integer (kopecks).")
        if not isinstance(currency, str) or len(currency.strip()) != 3:
            raise ValueError("Currency must be a 3-letter code.")
        self.kopecks = kopecks
        self.currency = currency.strip().upper()

    def __str__(self) -> str:
        """Format money as '12.34 UAH'."""
        sign = "-" if self.kopecks < 0 else ""
        major, minor = divmod(abs(self.kopecks), 100)
        return f"{sign}{major}.{minor:02d} {self.currency}"

    def __repr__(self) -> str:
        """Return unambiguous representation."""
        return f"Money({self.kopecks}, {self.currency!r})"

    def _check_currency(self, other: "Money") -> None:
        """Ensure matching currencies."""
        if self.currency != other.currency:
            raise ValueError(f"Currency mismatch: {self.currency} vs {other.currency}.")

    def __add__(self, other: object) -> "Money":
        """Add two Money objects of the same currency."""
        if not isinstance(other, Money):
            return NotImplemented
        self._check_currency(other)
        return Money(self.kopecks + other.kopecks, self.currency)

    def __radd__(self, other: object) -> "Money":
        """Support sum() starting from integer 0."""
        if other == 0:
            return Money(self.kopecks, self.currency)
        return NotImplemented

    def __sub__(self, other: object) -> "Money":
        """Subtract two Money objects of the same currency."""
        if not isinstance(other, Money):
            return NotImplemented
        self._check_currency(other)
        return Money(self.kopecks - other.kopecks, self.currency)

    def __mul__(self, factor: object) -> "Money":
        """Multiply Money by an integer factor."""
        if not isinstance(factor, int) or isinstance(factor, bool):
            return NotImplemented
        return Money(self.kopecks * factor, self.currency)

    def __rmul__(self, factor: object) -> "Money":
        """Support integer * Money."""
        return self.__mul__(factor)

    def __eq__(self, other: object) -> bool:
        """Check equality."""
        if not isinstance(other, Money):
            return NotImplemented
        return self.currency == other.currency and self.kopecks == other.kopecks

    def __lt__(self, other: object) -> bool:
        """Compare Money values of the same currency."""
        if not isinstance(other, Money):
            return NotImplemented
        self._check_currency(other)
        return self.kopecks < other.kopecks

    def __bool__(self) -> bool:
        """Return True if amount is non-zero."""
        return self.kopecks != 0


class TestMoney(unittest.TestCase):
    """Unit tests for Money."""

    def test_ops_and_sum(self) -> None:
        """Test +, -, *, comparison, and built-in sum()."""
        m1, m2 = Money(150, "UAH"), Money(250, "UAH")
        self.assertEqual(m1 + m2, Money(400, "UAH"))
        self.assertEqual(m2 - m1, Money(100, "UAH"))
        self.assertEqual(m1 * 3, Money(450, "UAH"))
        self.assertEqual(sum([m1, m2]), Money(400, "UAH"))
        self.assertLess(m1, m2)

    def test_zero_boundary(self) -> None:
        """Test zero amount truthiness."""
        z = Money(0, "USD")
        self.assertFalse(z)
        self.assertTrue(Money(1, "USD"))

    def test_currency_mismatch_error(self) -> None:
        """Test ValueError when operating on different currencies."""
        with self.assertRaises(ValueError):
            _ = Money(100, "UAH") + Money(100, "USD")
        with self.assertRaises(ValueError):
            _ = Money(100, "UAH") < Money(100, "EUR")


if __name__ == "__main__":
    total = sum([Money(1050, "UAH"), Money(250, "UAH")])
    print(f"Total: {total}")
    unittest.main()
