
from decimal import Decimal, ROUND_HALF_UP

class Money:
    """Stores money in kopecks."""

    def __init__(self, kopecks=0):
        """Initializes amount."""
        self.kopecks = kopecks

    @classmethod
    def from_float(cls, x):
        """Converts hryvnias to kopecks."""
        return cls(int((Decimal(str(x)) * 100).quantize(
            Decimal("1"), rounding=ROUND_HALF_UP)))

    @classmethod
    def from_string(cls, value):
        """Creates money from a string."""
        return cls.from_float(Decimal(value))

    def to_float(self):
        """Returns amount in hryvnias."""
        return self.kopecks / 100

    def __str__(self):
        """Formats amount."""
        return f"{self.kopecks / 100:.2f} UAH"


m1, m2, m3 = Money(), Money.from_float(12.50), Money.from_string("25.75")
print(m1)
print(m2)
print(m3)

assert m1.kopecks == 0
assert m2.kopecks == 1250
assert str(m3) == "25.75 UAH"
