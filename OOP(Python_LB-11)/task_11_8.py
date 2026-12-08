from abc import ABC, abstractmethod
from dataclasses import dataclass
import pytest


@dataclass(frozen=True)
class Order:
    order_id: str
    email: str
    total: float


class OrderRepository(ABC):
    @abstractmethod
    def save(self, order: Order) -> None: ...


class Notifier(ABC):
    @abstractmethod
    def notify(self, recipient: str, message: str) -> None: ...


class InMemoryRepository(OrderRepository):
    def __init__(self) -> None:
        self.orders: list[Order] = []

    def save(self, order: Order) -> None:
        self.orders.append(order)


class FakeNotifier(Notifier):
    def __init__(self) -> None:
        self.sent: list[tuple[str, str]] = []

    def notify(self, recipient: str, message: str) -> None:
        self.sent.append((recipient, message))


class OrderService:
    def __init__(self, repo: OrderRepository, notifier: Notifier) -> None:
        self.repo = repo
        self.notifier = notifier

    def place(self, order: Order) -> None:
        if order.total <= 0:
            raise ValueError("Total must be positive")
        self.repo.save(order)
        self.notifier.notify(order.email, f"Order {order.order_id} confirmed")


def test_place_order_with_fakes() -> None:
    repo, notifier = InMemoryRepository(), FakeNotifier()
    service = OrderService(repo, notifier)
    order = Order("ORD-1", "a@b.com", 150.0)

    service.place(order)
    assert repo.orders == [order]
    assert notifier.sent == [("a@b.com", "Order ORD-1 confirmed")]


def test_multiple_orders() -> None:
    repo, notifier = InMemoryRepository(), FakeNotifier()
    service = OrderService(repo, notifier)
    service.place(Order("1", "u1@test.com", 10.0))
    service.place(Order("2", "u2@test.com", 20.0))
    assert len(repo.orders) == 2 and len(notifier.sent) == 2


def test_invalid_order_total() -> None:
    repo, notifier = InMemoryRepository(), FakeNotifier()
    service = OrderService(repo, notifier)
    with pytest.raises(ValueError):
        service.place(Order("ORD-0", "a@b.com", 0.0))
    assert repo.orders == [] and notifier.sent == []


if __name__ == "__main__":
    r, n = InMemoryRepository(), FakeNotifier()
    OrderService(r, n).place(Order("ORD-42", "client@mail.com", 99.9))
    print("Saved:", r.orders, "| Sent:", n.sent)
