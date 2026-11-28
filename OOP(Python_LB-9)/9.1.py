import pytest


class BankError(Exception):
    """Base exception for banking operations."""


class InsufficientFundsError(BankError):
    """Raised when account balance is too low for withdrawal."""

    def __init__(self, balance: float, needed: float):
        self.balance = balance
        self.needed = needed
        super().__init__(f"Insufficient funds: balance={balance}, needed={needed}")


class AccountClosedError(BankError):
    """Raised when operating on a closed account."""

    def __init__(self, owner: str):
        self.owner = owner
        super().__init__(f"Account for '{owner}' is closed")


class Account:
    """Bank account supporting deposit, withdraw, and close."""

    def __init__(self, owner: str, balance: float = 0.0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self.owner = owner
        self.balance = balance
        self.closed = False

    def deposit(self, amount: float) -> float:
        """Deposit positive amount into the account."""
        if self.closed:
            raise AccountClosedError(self.owner)
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> float:
        """Withdraw amount if account is open and funds are sufficient."""
        if self.closed:
            raise AccountClosedError(self.owner)
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)
        self.balance -= amount
        return self.balance

    def close(self) -> None:
        """Close the bank account."""
        self.closed = True


if __name__ == "__main__":
    acc = Account("Olena", 100.0)
    acc.deposit(50.0)
    for action in [lambda: acc.withdraw(200.0), lambda: (acc.close(), acc.deposit(10.0))]:
        try:
            action()
        except BankError as e:
            print(f"Caught BankError ({type(e).__name__}): {e}")


def test_account_normal():
    acc = Account("Ivan", 100)
    assert acc.deposit(50) == 150
    assert acc.withdraw(150) == 0


def test_insufficient_funds():
    acc = Account("Ivan", 40)
    with pytest.raises(BankError) as exc:
        acc.withdraw(100)
    assert isinstance(exc.value, InsufficientFundsError)
    assert exc.value.balance == 40 and exc.value.needed == 100


def test_account_closed_and_invalid():
    acc = Account("Ivan", 10)
    acc.close()
    with pytest.raises(AccountClosedError) as exc:
        acc.deposit(20)
    assert exc.value.owner == "Ivan"
    with pytest.raises(ValueError):
        Account("Bad", -1)
