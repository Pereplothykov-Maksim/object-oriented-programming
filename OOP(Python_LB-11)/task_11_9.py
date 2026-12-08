from abc import ABC, abstractmethod
from dataclasses import dataclass
import pytest


@dataclass(frozen=True)
class Employee:
    emp_id: str
    name: str
    base_salary: float


class SalaryStrategy(ABC):
    @abstractmethod
    def calculate(self, emp: Employee) -> float: ...


class DeveloperSalary(SalaryStrategy):
    def calculate(self, emp: Employee) -> float:
        return round(emp.base_salary * 1.2, 2)


class ManagerSalary(SalaryStrategy):
    def calculate(self, emp: Employee) -> float:
        return round(emp.base_salary + 1000.0, 2)


class EmployeeRepository(ABC):
    @abstractmethod
    def save(self, emp: Employee, pay: float) -> None: ...


class MemoryEmployeeRepo(EmployeeRepository):
    def __init__(self) -> None:
        self.records: dict[str, float] = {}

    def save(self, emp: Employee, pay: float) -> None:
        self.records[emp.emp_id] = pay


class PayslipFormatter(ABC):
    @abstractmethod
    def format(self, emp: Employee, pay: float) -> str: ...


class SimplePayslip(PayslipFormatter):
    def format(self, emp: Employee, pay: float) -> str:
        return f"Payslip[{emp.emp_id}] {emp.name}: {pay:.2f}"


class Payroll:
    def __init__(self, repo: EmployeeRepository, fmt: PayslipFormatter) -> None:
        self.repo = repo
        self.fmt = fmt

    def process(self, emp: Employee, strategy: SalaryStrategy) -> str:
        if emp.base_salary < 0:
            raise ValueError("Negative salary")
        pay = strategy.calculate(emp)
        self.repo.save(emp, pay)
        return self.fmt.format(emp, pay)


def test_payroll_strategies() -> None:
    repo = MemoryEmployeeRepo()
    payroll = Payroll(repo, SimplePayslip())
    dev = Employee("E1", "Alice", 3000.0)
    mgr = Employee("E2", "Bob", 3000.0)

    assert payroll.process(dev, DeveloperSalary()) == "Payslip[E1] Alice: 3600.00"
    assert payroll.process(mgr, ManagerSalary()) == "Payslip[E2] Bob: 4000.00"
    assert repo.records == {"E1": 3600.0, "E2": 4000.0}


def test_ocp_extension_intern() -> None:
    class InternSalary(SalaryStrategy):
        def calculate(self, emp: Employee) -> float:
            return emp.base_salary

    repo = MemoryEmployeeRepo()
    payroll = Payroll(repo, SimplePayslip())
    out = payroll.process(Employee("E3", "Tim", 800.0), InternSalary())
    assert out == "Payslip[E3] Tim: 800.00"


def test_zero_and_negative_salary() -> None:
    payroll = Payroll(MemoryEmployeeRepo(), SimplePayslip())
    assert payroll.process(Employee("E4", "Zero", 0.0), DeveloperSalary()) == "Payslip[E4] Zero: 0.00"
    with pytest.raises(ValueError):
        payroll.process(Employee("E5", "Bad", -100.0), DeveloperSalary())


if __name__ == "__main__":
    p = Payroll(MemoryEmployeeRepo(), SimplePayslip())
    print(p.process(Employee("1", "Olena", 4000), DeveloperSalary()))
