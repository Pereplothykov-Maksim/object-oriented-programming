from abc import ABC
import pytest


class InvalidTransition(Exception):
    """Raised on illegal order state transition."""


class OrderState(ABC):
    """State pattern base class defining allowed transitions."""

    name: str = ""

    def pay(self, order: "Order") -> None:
        raise InvalidTransition(f"Cannot pay in {self.name} state")

    def ship(self, order: "Order") -> None:
        raise InvalidTransition(f"Cannot ship in {self.name} state")

    def deliver(self, order: "Order") -> None:
        raise InvalidTransition(f"Cannot deliver in {self.name} state")

    def cancel(self, order: "Order") -> None:
        raise InvalidTransition(f"Cannot cancel in {self.name} state")


class NewState(OrderState):
    name = "New"

    def pay(self, order: "Order") -> None:
        order.state = PaidState()

    def cancel(self, order: "Order") -> None:
        order.state = CancelledState()


class PaidState(OrderState):
    name = "Paid"

    def ship(self, order: "Order") -> None:
        order.state = ShippedState()

    def cancel(self, order: "Order") -> None:
        order.state = CancelledState()


class ShippedState(OrderState):
    name = "Shipped"

    def deliver(self, order: "Order") -> None:
        order.state = DeliveredState()


class DeliveredState(OrderState):
    name = "Delivered"


class CancelledState(OrderState):
    name = "Cancelled"


class Order:
    """State pattern context delegating lifecycle actions to current OrderState."""

    def __init__(self) -> None:
        self.state: OrderState = NewState()

    def pay(self) -> None:
        self.state.pay(self)

    def ship(self) -> None:
        self.state.ship(self)

    def deliver(self) -> None:
        self.state.deliver(self)

    def cancel(self) -> None:
        self.state.cancel(self)


def test_full_happy_path() -> None:
    o = Order()
    assert o.state.name == "New"
    o.pay()
    o.ship()
    o.deliver()
    assert o.state.name == "Delivered"


def test_cancellation_allowed_and_forbidden() -> None:
    o1 = Order()
    o1.cancel()
    assert o1.state.name == "Cancelled"

    o2 = Order()
    o2.pay()
    o2.cancel()
    assert o2.state.name == "Cancelled"

    o3 = Order()
    o3.pay()
    o3.ship()
    with pytest.raises(InvalidTransition):
        o3.cancel()


def test_illegal_skip_transition() -> None:
    o = Order()
    with pytest.raises(InvalidTransition):
        o.ship()


if __name__ == "__main__":
    order = Order()
    order.pay()
    order.ship()
    print("Order state:", order.state.name)
