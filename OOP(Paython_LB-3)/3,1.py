import pytest


class BankAccount:
    """Bank account with read-only balance and operation history."""

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        """Initialize account with owner name and non-negative balance."""
        if not owner.strip() or balance < 0:
            raise ValueError("Invalid owner or negative initial balance.")
        self._owner = owner.strip()
        self._balance = float(balance)
        self._history: list[str] = []

    @property
    def balance(self) -> float:
        """Return current balance (read-only)."""
        return self._balance

    def deposit(self, amount: float) -> None:
        """Add positive amount to balance."""
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self._balance += amount
        self._history.append(f"+{amount}")

    def withdraw(self, amount: float) -> None:
        """Subtract positive amount if funds are sufficient."""
        if amount <= 0 or amount > self._balance:
            raise ValueError("Invalid withdrawal amount.")
        self._balance -= amount
        self._history.append(f"-{amount}")

    def history(self) -> list[str]:
        """Return a shallow copy of transaction history."""
        return self._history.copy()


def test_bank_account() -> None:
    """Test normal operations, zero boundary, and invalid cases."""
    acc = BankAccount("Alice", 100)
    acc.deposit(50)
    acc.withdraw(150)
    assert acc.balance == 0.0  # Boundary: zero balance

    hist = acc.history()
    hist.append("fake")
    assert len(acc.history()) == 2  # Copy protection

    with pytest.raises(ValueError):
        acc.withdraw(1)
    with pytest.raises(AttributeError):
        acc.balance = 500
        
if __name__ == "__main__":
    acc = BankAccount("Alice", 100)
    acc.deposit(50)
    acc.withdraw(30)
    print("Balance:", acc.balance)
    print("History:", acc.history())
    test_bank_account()
    print("All tests passed successfully!")
