from abc import ABC, abstractmethod
import pytest


class StockObserver(ABC):
    """Observer pattern subscriber interface."""

    @abstractmethod
    def update(self, symbol: str, price: float) -> None: ...


class PriceLogger(StockObserver):
    """Logs price change history."""

    def __init__(self) -> None:
        self.history: list[tuple[str, float]] = []

    def update(self, symbol: str, price: float) -> None:
        self.history.append((symbol, price))


class AlertObserver(StockObserver):
    """Triggers alerts when price exceeds threshold."""

    def __init__(self, threshold: float) -> None:
        self.threshold = threshold
        self.alerts: list[str] = []

    def update(self, symbol: str, price: float) -> None:
        if price > self.threshold:
            self.alerts.append(f"{symbol} exceeded {self.threshold}: {price}")


class Stock:
    """Observer pattern subject notifying attached observers on price changes."""

    def __init__(self, symbol: str, price: float) -> None:
        if price < 0:
            raise ValueError("Negative price")
        self.symbol = symbol
        self._price = price
        self._observers: list[StockObserver] = []

    def attach(self, obs: StockObserver) -> None:
        if obs not in self._observers:
            self._observers.append(obs)

    def detach(self, obs: StockObserver) -> None:
        if obs in self._observers:
            self._observers.remove(obs)

    def set_price(self, price: float) -> None:
        if price < 0:
            raise ValueError("Negative price")
        self._price = price
        for obs in list(self._observers):
            obs.update(self.symbol, price)


def test_attach_notify_and_detach() -> None:
    stock = Stock("AAPL", 150.0)
    logger, alert = PriceLogger(), AlertObserver(160.0)
    stock.attach(logger)
    stock.attach(alert)

    stock.set_price(155.0)
    stock.set_price(165.0)
    assert logger.history == [("AAPL", 155.0), ("AAPL", 165.0)]
    assert alert.alerts == ["AAPL exceeded 160.0: 165.0"]

    stock.detach(logger)
    stock.set_price(170.0)
    assert len(logger.history) == 2


def test_extension_custom_observer() -> None:
    class MinTracker(StockObserver):
        def __init__(self) -> None:
            self.lowest: float | None = None

        def update(self, symbol: str, price: float) -> None:
            self.lowest = price if self.lowest is None else min(self.lowest, price)

    s, tracker = Stock("TSLA", 200.0), MinTracker()
    s.attach(tracker)
    s.set_price(180.0)
    s.set_price(190.0)
    assert tracker.lowest == 180.0


def test_negative_price_error() -> None:
    with pytest.raises(ValueError):
        Stock("BAD", -1.0)
    with pytest.raises(ValueError):
        Stock("OK", 10.0).set_price(-5.0)


if __name__ == "__main__":
    st = Stock("NVDA", 100.0)
    lg, al = PriceLogger(), AlertObserver(120.0)
    st.attach(lg)
    st.attach(al)
    st.set_price(125.0)
    print("History:", lg.history, "| Alerts:", al.alerts)
