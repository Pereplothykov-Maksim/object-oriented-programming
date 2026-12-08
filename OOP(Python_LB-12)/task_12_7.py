from dataclasses import dataclass


@dataclass(frozen=True)
class Invoice:
    """Domain entity representing an invoice without persistence logic."""

    number: str
    amount: float

    def __post_init__(self) -> None:
        if not self.number.strip() or self.amount < 0:
            raise ValueError("Invalid invoice data.")


class InvoiceRepository:
    """GRASP Pure Fabrication: synthetic storage class keeping Invoice decoupled from persistence."""

    def __init__(self) -> None:
        self._items: dict[str, Invoice] = {}

    def save(self, invoice: Invoice) -> None:
        """Store or overwrite an invoice by its number."""
        self._items[invoice.number] = invoice

    def find(self, number: str) -> Invoice | None:
        """Return matching Invoice or None if absent."""
        return self._items.get(number)

    def total_amount(self) -> float:
        """Return sum of amounts for all stored invoices."""
        return round(sum(inv.amount for inv in self._items.values()), 2)


if __name__ == "__main__":
    repo = InvoiceRepository()
    repo.save(Invoice("INV-1", 100.0))
    repo.save(Invoice("INV-1", 250.0))
    repo.save(Invoice("INV-2", 50.0))
    assert repo.find("INV-1") == Invoice("INV-1", 250.0)
    assert repo.find("MISSING") is None
    assert repo.total_amount() == 300.0
    print("Invoices total:", repo.total_amount())
