import pytest

class Employee:
    """Base employee class."""
    def __init__(self, name: str, rate: float):
        if not name or rate < 0: raise ValueError("Invalid employee data")
        self.name, self.rate = name, rate
    def pay(self) -> float: return self.rate

class Manager(Employee):
    """Manager with bonus."""
    def __init__(self, name: str, rate: float, bonus: float):
        super().__init__(name, rate)
        if bonus < 0: raise ValueError("Negative bonus")
        self.bonus = bonus
    def pay(self) -> float: return super().pay() + self.bonus

class Developer(Employee):
    """Developer with grade allowance."""
    def __init__(self, name: str, rate: float, allowance: float):
        super().__init__(name, rate)
        if allowance < 0: raise ValueError("Negative allowance")
        self.allowance = allowance
    def pay(self) -> float: return super().pay() + self.allowance

def total_payroll(staff: list[Employee]) -> float:
    return sum(e.pay() for e in staff)

if __name__ == "__main__":
    team = [Employee("Ann", 1000), Manager("Bob", 2000, 500), Developer("Max", 2500, 700)]
    print("Total payroll:", total_payroll(team))

def test_5_3():
    m, d = Manager("Bob", 2000, 500), Developer("Max", 2500, 0)
    assert isinstance(m, Employee) and total_payroll([m, d]) == 5000
    assert total_payroll([]) == 0
    with pytest.raises(ValueError): Manager("Bob", 1000, -50)
