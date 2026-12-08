"""Task 13.10 — Mini-project Shop combining Factory, Observer, Strategy, Decorator & Command."""
from abc import ABC, abstractmethod
from collections.abc import Callable
from dataclasses import dataclass
import pytest


# --- 1. Factory Pattern (Products with different VAT) ---
class Product(ABC):
    """Abstract shop product."""

    @abstractmethod
    def title(self) -> str: ...

    @abstractmethod
    def price_with_vat(self) -> float: ...


@dataclass(frozen=True)
class Book(Product):
    """Book with 5% VAT."""

    name: str
    base: float

    def title(self) -> str:
        return self.name

    def price_with_vat(self) -> float:
        return round(self.base * 1.05, 2)


@dataclass(frozen=True)
class Electronics(Product):
    """Electronics with 20% VAT."""

    name: str
    base: float

    def title(self) -> str:
        return self.name

    def price_with_vat(self) -> float:
        return round(self.base * 1.20, 2)


class ProductFactory:
    """Factory pattern creating products with category-specific VAT."""

    def __init__(self) -> None:
        self._creators: dict[str, Callable[[str, float], Product]] = {
            "book": Book,
            "electronics": Electronics,
        }

    def register(self, kind: str, creator: Callable[[str, float], Product]) -> None:
        self._creators[kind] = creator

    def create(self, kind: str, name: str, base: float) -> Product:
        if base < 0 or kind not in self._creators:
            raise ValueError("Invalid product kind or negative price")
        return self._creators[kind](name, base)


# --- 2. Decorator Pattern (Optional Gift Wrap) ---
class GiftWrap(Product):
    """Decorator pattern adding gift-wrapping fee to any Product."""

    def __init__(self, product: Product, fee: float = 5.0) -> None:
        self._p = product
        self._fee = fee

    def title(self) -> str:
        return f"{self._p.title()} + GiftWrap"

    def price_with_vat(self) -> float:
        return round(self._p.price_with_vat() + self._fee, 2)


# --- 3. Strategy Pattern (Discounts) ---
class DiscountStrategy(ABC):
    """Strategy pattern interface for cart discounts."""

    @abstractmethod
    def apply(self, subtotal: float) -> float: ...


class NoDiscount(DiscountStrategy):
    def apply(self, subtotal: float) -> float:
        return subtotal


class PercentDiscount(DiscountStrategy):
    def __init__(self, pct: float) -> None:
        self._pct = pct

    def apply(self, subtotal: float) -> float:
        return round(subtotal * (1 - self._pct / 100), 2)


# --- 4. Observer Pattern (Cart Events) ---
class CartObserver(ABC):
    """Observer pattern listener for cart mutations."""

    @abstractmethod
    def on_change(self, event: str, item: Product) -> None: ...


class EventLogObserver(CartObserver):
    def __init__(self) -> None:
        self.events: list[tuple[str, str]] = []

    def on_change(self, event: str, item: Product) -> None:
        self.events.append((event, item.title()))


class Cart:
    """Observable shopping cart supporting Strategy pricing."""

    def __init__(self) -> None:
        self.items: list[Product] = []
        self._observers: list[CartObserver] = []

    def attach(self, obs: CartObserver) -> None:
        self._observers.append(obs)

    def _notify(self, event: str, item: Product) -> None:
        for obs in self._observers:
            obs.on_change(event, item)

    def add(self, item: Product) -> None:
        self.items.append(item)
        self._notify("added", item)

    def remove(self, item: Product) -> None:
        self.items.remove(item)
        self._notify("removed", item)

    def checkout(self, discount: DiscountStrategy) -> float:
        subtotal = round(sum(i.price_with_vat() for i in self.items), 2)
        return discount.apply(subtotal)


# --- 5. Command Pattern (Add/Remove with Undo) ---
class CartCommand(ABC):
    """Command pattern interface for reversible cart actions."""

    @abstractmethod
    def execute(self) -> None: ...

    @abstractmethod
    def undo(self) -> None: ...


class AddItemCmd(CartCommand):
    def __init__(self, cart: Cart, item: Product) -> None:
        self._cart, self._item = cart, item

    def execute(self) -> None:
        self._cart.add(self._item)

    def undo(self) -> None:
        self._cart.remove(self._item)


class RemoveItemCmd(CartCommand):
    def __init__(self, cart: Cart, item: Product) -> None:
        self._cart, self._item = cart, item

    def execute(self) -> None:
        self._cart.remove(self._item)

    def undo(self) -> None:
        self._cart.add(self._item)


class CommandHistory:
    def __init__(self) -> None:
        self._stack: list[CartCommand] = []

    def run(self, cmd: CartCommand) -> None:
        cmd.execute()
        self._stack.append(cmd)

    def undo(self) -> None:
        if self._stack:
            self._stack.pop().undo()


def test_full_shop_workflow() -> None:
    factory = ProductFactory()
    book = factory.create("book", "Clean Code", 100.0)  # 105.0
    phone = GiftWrap(factory.create("electronics", "Phone", 500.0), 10.0)  # 600 + 10 = 610.0

    cart, log, hist = Cart(), EventLogObserver(), CommandHistory()
    cart.attach(log)

    hist.run(AddItemCmd(cart, book))
    hist.run(AddItemCmd(cart, phone))
    assert cart.checkout(PercentDiscount(10)) == 643.5  # (105 + 610) * 0.9

    hist.undo()
    assert cart.checkout(NoDiscount()) == 105.0
    assert log.events == [
        ("added", "Clean Code"),
        ("added", "Phone + GiftWrap"),
        ("removed", "Phone + GiftWrap"),
    ]


def test_extensibility_new_product_and_discount() -> None:
    @dataclass(frozen=True)
    class Food(Product):
        name: str
        base: float

        def title(self) -> str:
            return self.name

        def price_with_vat(self) -> float:
            return self.base

    class FixedOff(DiscountStrategy):
        def apply(self, subtotal: float) -> float:
            return max(0.0, subtotal - 20.0)

    f = ProductFactory()
    f.register("food", Food)
    c = Cart()
    c.add(f.create("food", "Apple", 50.0))
    assert c.checkout(FixedOff()) == 30.0


def test_invalid_factory_and_empty_undo() -> None:
    f = ProductFactory()
    with pytest.raises(ValueError):
        f.create("unknown", "X", 10.0)
    with pytest.raises(ValueError):
        f.create("book", "X", -5.0)
    CommandHistory().undo()  # safe no-op


if __name__ == "__main__":
    pf = ProductFactory()
    shop_cart, hist = Cart(), CommandHistory()
    hist.run(AddItemCmd(shop_cart, GiftWrap(pf.create("book", "Design Patterns", 100.0))))
    print("Total with 10% off:", shop_cart.checkout(PercentDiscount(10)))
