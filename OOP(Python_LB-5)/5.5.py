import pytest

class Account:
    """Base bank account."""
    def __init__(self, balance: float = 0.0):
        if balance < 0: raise ValueError("Negative initial balance")
        self.balance = balance
    def withdraw(self, amount: float) -> float:
        if amount <= 0 or amount > self.balance: raise ValueError("Invalid withdrawal")
        self.balance -= amount
        return self.balance

class SavingsAccount(Account):
    """Account with interest rate."""
    def __init__(self, balance: float, rate: float):
        super().__init__(balance)
        if rate < 0: raise ValueError("Negative rate")
        self.rate = rate
    def add_interest(self) -> float:
        self.balance += self.balance * self.rate
        return self.balance

class CheckingAccount(Account):
    """Account with overdraft limit."""
    def __init__(self, balance: float, overdraft: float):
        super().__init__(balance)
        if overdraft < 0: raise ValueError("Negative overdraft")
        self.overdraft = overdraft
    def withdraw(self, amount: float) -> float:
        if amount <= 0 or amount > self.balance + self.overdraft:
            raise ValueError("Exceeds overdraft limit")
        self.balance -= amount
        return self.balance

if __name__ == "__main__":
    sa = SavingsAccount(1000, 0.05)
    ca = CheckingAccount(200, 300)
    print("Savings after interest:", sa.add_interest())
    print("Checking after overdraft:", ca.withdraw(450))

def test_5_5():
    sa, ca = SavingsAccount(100, 0.1), CheckingAccount(50, 100)
    assert isinstance(sa, Account) and pytest.approx(sa.add_interest()) == 110
    assert ca.withdraw(150) == -100
    with pytest.raises(ValueError): ca.withdraw(1)
