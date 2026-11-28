from abc import ABC, abstractmethod
import math, pytest

class PaymentMethod(ABC):
    """Abstract payment method."""
    @abstractmethod
    def pay(self, amount: float) -> tuple[float, float]: """Return (total, fee)."""

class Card(PaymentMethod):
    """Card (1.5%)."""
    def pay(self, amount: float) -> tuple[float, float]:
        if amount <= 0: raise ValueError("Invalid amount")
        return (amount * 1.015, amount * 0.015)

class PayPal(PaymentMethod):
    """PayPal (3% + 5)."""
    def pay(self, amount: float) -> tuple[float, float]:
        if amount <= 0: raise ValueError("Invalid amount")
        fee = amount * 0.03 + 5.0
        return (amount + fee, fee)

class Crypto(PaymentMethod):
    """Crypto (0.5%)."""
    def pay(self, amount: float) -> tuple[float, float]:
        if amount <= 0: raise ValueError("Invalid amount")
        return (amount * 1.005, amount * 0.005)

def cheapest(methods: list[PaymentMethod], amount: float) -> PaymentMethod:
    """Find cheapest payment method."""
    if not methods: raise ValueError("No methods")
    return min(methods, key=lambda m: m.pay(amount))

if __name__ == "__main__":
    print(type(cheapest([Card(), PayPal(), Crypto()], 1000)).__name__)

def test_pay_normal():
    assert math.isclose(Card().pay(100), 101.5)
    assert math.isclose(PayPal().pay(100), 8.0)

def test_cheapest():
    c, p, cr = Card(), PayPal(), Crypto()
    assert cheapest([p, c, cr], 100) is cr

def test_pay_invalid():
    with pytest.raises(ValueError): cheapest([], 100)
    with pytest.raises(ValueError): Crypto().pay(0)
