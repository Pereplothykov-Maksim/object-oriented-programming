from abc import ABC, abstractmethod
from dataclasses import dataclass


class RateProvider(ABC):
    """GRASP Protected Variations: stable interface shielding Money from exchange source changes."""

    @abstractmethod
    def rate(self, src: str, dst: str) -> float:
        """Return conversion multiplier from src to dst currency."""


class FixedRates(RateProvider):
    """Provides static predefined currency exchange rates."""

    def __init__(self, rates: dict[tuple[str, str], float]) -> None:
        self._rates = dict(rates)

    def rate(self, src: str, dst: str) -> float:
        """Lookup fixed rate or return 1.0 for identical currencies."""
        if src == dst:
            return 1.0
        if (src, dst) not in self._rates:
            raise KeyError(f"No rate for {src}->{dst}")
        return self._rates[(src, dst)]


class CachedRates(RateProvider):
    """Caching wrapper around another RateProvider tracking upstream lookups."""

    def __init__(self, source: RateProvider) -> None:
        self._source = source
        self._cache: dict[tuple[str, str], float] = {}
        self.source_calls: int = 0

    def rate(self, src: str, dst: str) -> float:
        """Return cached rate or query upstream source on cache miss."""
        key = (src, dst)
        if key not in self._cache:
            self.source_calls += 1
            self._cache[key] = self._source.rate(src, dst)
        return self._cache[key]


@dataclass(frozen=True)
class Money:
    """Immutable monetary value supporting currency conversion via RateProvider."""

    amount: float
    currency: str

    def convert(self, to: str, provider: RateProvider) -> "Money":
        """Convert amount to target currency using any RateProvider."""
        return Money(round(self.amount * provider.rate(self.currency, to), 2), to)


if __name__ == "__main__":
    fixed = FixedRates({("USD", "UAH"): 41.5})
    cached = CachedRates(fixed)
    usd = Money(10.0, "USD")

    assert usd.convert("UAH", fixed) == Money(415.0, "UAH")
    assert usd.convert("UAH", cached) == Money(415.0, "UAH")
    assert usd.convert("UAH", cached) == Money(415.0, "UAH")
    assert cached.source_calls == 1
    print("Converted:", usd.convert("UAH", cached), "| Upstream calls:", cached.source_calls)
