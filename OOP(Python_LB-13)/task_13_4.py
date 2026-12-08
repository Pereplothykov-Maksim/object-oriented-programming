from abc import ABC, abstractmethod
import pytest


class TemperatureSensor(ABC):
    """Target temperature interface."""

    @abstractmethod
    def celsius(self) -> float: ...


class Logger(ABC):
    """Target logger interface."""

    @abstractmethod
    def log(self, msg: str) -> None: ...


class LegacySensor:
    """Adaptee returning Fahrenheit."""

    def __init__(self, f: float) -> None:
        self._f = f

    def read_fahrenheit(self) -> float:
        return self._f


class OldLogger:
    """Adaptee requiring log level."""

    def __init__(self) -> None:
        self.entries: list[str] = []

    def write_line(self, level: str, text: str) -> None:
        self.entries.append(f"[{level}] {text}")


class SensorAdapter(TemperatureSensor):
    """Adapter pattern: converts LegacySensor Fahrenheit to Celsius."""

    def __init__(self, legacy: LegacySensor) -> None:
        self._legacy = legacy

    def celsius(self) -> float:
        return round((self._legacy.read_fahrenheit() - 32) * 5 / 9, 2)


class LoggerAdapter(Logger):
    """Adapter pattern: adapts OldLogger to Logger interface."""

    def __init__(self, old: OldLogger, level: str = "INFO") -> None:
        self._old = old
        self._level = level

    def log(self, msg: str) -> None:
        if not msg:
            raise ValueError("Empty message")
        self._old.write_line(self._level, msg)


def check(sensor: TemperatureSensor, logger: Logger) -> float:
    c = sensor.celsius()
    logger.log(f"{c}C")
    return c


def test_adapters() -> None:
    old = OldLogger()
    assert check(SensorAdapter(LegacySensor(68)), LoggerAdapter(old)) == 20.0
    assert check(SensorAdapter(LegacySensor(32)), LoggerAdapter(old)) == 0.0
    assert old.entries == ["[INFO] 20.0C", "[INFO] 0.0C"]


def test_new_adapter_extension() -> None:
    class KelvinAdapter(TemperatureSensor):
        def celsius(self) -> float:
            return 0.0

    old = OldLogger()
    assert check(KelvinAdapter(), LoggerAdapter(old, "WARN")) == 0.0
    assert old.entries == ["[WARN] 0.0C"]


def test_empty_msg() -> None:
    with pytest.raises(ValueError):
        LoggerAdapter(OldLogger()).log("")


if __name__ == "__main__":
    lg = OldLogger()
    print("Temp:", check(SensorAdapter(LegacySensor(77)), LoggerAdapter(lg)), lg.entries)
