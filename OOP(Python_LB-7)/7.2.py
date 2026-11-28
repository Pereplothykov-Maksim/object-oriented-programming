from abc import ABC, abstractmethod
import pytest

class Report(ABC):
    """Template method base class for reports."""
    def build(self) -> str:
        return "\n".join([self.header(), *self.rows(), self.footer()])
    @abstractmethod
    def header(self) -> str: """Return report header."""
    @abstractmethod
    def rows(self) -> list[str]: """Return report lines."""
    def footer(self) -> str: return "--- End of Report ---"

class SalesReport(Report):
    """Sales report with total sum in footer."""
    def __init__(self, sales: dict[str, float]):
        self.sales = sales
    def header(self) -> str: return "=== SALES REPORT ==="
    def rows(self) -> list[str]: return [f"{k}: {v:.2f}" for k, v in self.sales.items()]
    def footer(self) -> str: return f"Total: {sum(self.sales.values()):.2f}"

class InventoryReport(Report):
    """Inventory report using default footer."""
    def __init__(self, items: list[str]):
        self.items = items
    def header(self) -> str: return "=== INVENTORY ==="
    def rows(self) -> list[str]: return [f"- {item}" for item in self.items]

if __name__ == "__main__":
    reports: list[Report] = [SalesReport({"Laptop": 1200, "Mouse": 50}), InventoryReport(["Desk", "Chair"])]
    for r in reports:
        print(r.build(), "\n")

def test_reports_normal():
    s = SalesReport({"Book": 100, "Pen": 20}).build()
    assert "Book: 100.00" in s and "Total: 120.00" in s
    i = InventoryReport(["Box"]).build()
    assert "- Box" in i and "--- End of Report ---" in i

def test_reports_empty():
    assert "Total: 0.00" in SalesReport({}).build()
    assert "--- End of Report ---" in InventoryReport([]).build()

def test_report_abstract_error():
    with pytest.raises(TypeError):
        Report()  # type: ignore
