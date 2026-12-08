"""
Responsibility Assignment Table (Cinema Seat Booking):
+------------------------------------------+-------------------+----------------------+
| Responsibility                           | Class             | GRASP Principle      |
+------------------------------------------+-------------------+----------------------+
| Calculate seat price by category         | PriceRule         | Polymorphism         |
| Validate seat availability & create book | Session           | Information Expert / |
|                                          |                   | Creator              |
| Represent immutable booking record       | Booking           | Information Expert   |
| Persist & query bookings in memory       | BookingRepository | Pure Fabrication     |
| Handle booking request & format errors   | BookingController | Controller           |
+------------------------------------------+-------------------+----------------------+
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass


class PriceRule(ABC):
    """GRASP Polymorphism: computes ticket price according to seat tier."""

    @abstractmethod
    def price(self, base_price: float) -> float:
        """Return calculated price from base session price."""


class Standard(PriceRule):
    """Standard seat pricing (1.0x base price)."""

    def price(self, base_price: float) -> float:
        """Return base price."""
        return round(base_price, 2)


class Vip(PriceRule):
    """VIP seat pricing (1.5x base price)."""

    def price(self, base_price: float) -> float:
        """Return 150% of base price."""
        return round(base_price * 1.5, 2)


@dataclass(frozen=True)
class Booking:
    """GRASP Information Expert: holds immutable details of a confirmed booking."""

    session_id: str
    seat: str
    guest: str
    total: float


class Session:
    """GRASP Information Expert & Creator: owns seat map and creates Booking instances."""

    def __init__(self, session_id: str, base_price: float, seats: dict[str, PriceRule]) -> None:
        self.session_id = session_id
        self._base_price = base_price
        self._seats = dict(seats)
        self._taken: set[str] = set()

    def book(self, seat: str, guest: str) -> Booking:
        """Reserve an available seat and return a new Booking."""
        if seat not in self._seats:
            raise ValueError(f"Seat '{seat}' does not exist.")
        if seat in self._taken:
            raise ValueError(f"Seat '{seat}' is already booked.")
        self._taken.add(seat)
        cost = self._seats[seat].price(self._base_price)
        return Booking(self.session_id, seat, guest, cost)


class BookingRepository:
    """GRASP Pure Fabrication: isolates booking persistence from domain classes."""

    def __init__(self) -> None:
        self._records: list[Booking] = []

    def save(self, booking: Booking) -> None:
        """Persist a booking record."""
        self._records.append(booking)

    def all(self) -> tuple[Booking, ...]:
        """Return all persisted bookings."""
        return tuple(self._records)


class BookingController:
    """GRASP Controller: coordinates booking workflow and converts errors to response dicts."""

    def __init__(self, session: Session, repo: BookingRepository) -> None:
        self._session = session
        self._repo = repo

    def reserve(self, seat: str, guest: str) -> dict[str, object]:
        """Process reservation request and return structured status dictionary."""
        try:
            booking = self._session.book(seat, guest)
            self._repo.save(booking)
            return {"ok": True, "booking": booking}
        except ValueError as err:
            return {"ok": False, "error": str(err)}


if __name__ == "__main__":
    session = Session("S1", 200.0, {"A1": Standard(), "V1": Vip()})
    repo = BookingRepository()
    ctrl = BookingController(session, repo)

    res_ok = ctrl.reserve("V1", "Olena")
    res_dup = ctrl.reserve("V1", "Ivan")
    res_bad = ctrl.reserve("Z9", "Ivan")

    assert res_ok == {"ok": True, "booking": Booking("S1", "V1", "Olena", 300.0)}
    assert res_dup["ok"] is False and "already booked" in str(res_dup["error"])
    assert res_bad["ok"] is False and "does not exist" in str(res_bad["error"])
    print("OK:", res_ok)
    print("Error:", res_dup)
