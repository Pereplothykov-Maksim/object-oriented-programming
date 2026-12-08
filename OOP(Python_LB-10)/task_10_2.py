from dataclasses import FrozenInstanceError, dataclass
import pytest


@dataclass(frozen=True)
class Money:
    """Immutable representation of monetary value with currency."""

    amount: float
    currency: str = "UAH"

    def __post_init__(self) -> None:
        """Validate amount and currency upon initialization."""
        if self.amount < 0:
            raise ValueError("Amount cannot be negative.")
        if not self.currency or not self.currency.strip():
            raise ValueError("Currency cannot be empty.")

    def add(self, other: "Money") -> "Money":
        """Return a new Money instance representing the sum of two Money objects."""
        if not isinstance(other, Money):
            raise TypeError("Can only add Money to Money.")
        if self.currency != other.currency:
            raise ValueError(f"Currency mismatch: {self.currency} vs {other.currency}")
        return Money(round(self.amount + other.amount, 2), self.currency)


def demo() -> None:
    """Demonstrate Money addition, hashability, and immutability."""
    print("=== Task 10.2 Demo ===")
    m1 = Money(100.50)
    m2 = Money(49.50, "UAH")
    total = m1.add(m2)
    print(f"{m1} + {m2} = {total}")

    unique_money = {Money(50, "USD"), Money(50, "USD"), Money(10, "EUR")}
    print("Set of Money:", unique_money)
    rates = {Money(50, "USD"): "Fifty Dollars"}
    print("Dict lookup:", rates[Money(50, "USD")])

    try:
        m1.amount = 200.0  # type: ignore[misc]
    except FrozenInstanceError as exc:
        print("Caught expected mutation error:", type(exc).__name__, exc)


def test_money_add_and_immutability() -> None:
    """Test valid addition and verify FrozenInstanceError on mutation."""
    m1 = Money(100.50)
    m2 = Money(49.50, "UAH")
    total = m1.add(m2)

    assert total == Money(150.0, "UAH")
    with pytest.raises(FrozenInstanceError):
        m1.amount = 200.0  # type: ignore[misc]


def test_money_hashability() -> None:
    """Test that Money instances can be used in sets and as dict keys."""
    m1 = Money(50, "USD")
    m2 = Money(50, "USD")
    m3 = Money(0, "EUR")

    wallet_set = {m1, m2, m3}
    assert len(wallet_set) == 2

    rates = {m1: "Fifty Dollars", m3: "Zero Euros"}
    assert rates[m2] == "Fifty Dollars"


def test_money_validation_errors() -> None:
    """Test invalid amounts, empty currency, and mismatched currency addition."""
    with pytest.raises(ValueError):
        Money(-10)
    with pytest.raises(ValueError):
        Money(10, "")
    with pytest.raises(ValueError):
        Money(10, "UAH").add(Money(10, "USD"))


if __name__ == "__main__":
    demo()
