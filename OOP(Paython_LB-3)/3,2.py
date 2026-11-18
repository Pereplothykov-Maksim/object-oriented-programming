import pytest


class Temperature:
    """Temperature converter with absolute zero validation."""

    def __init__(self, celsius: float = 0.0) -> None:
        """Initialize temperature in Celsius."""
        self.celsius = celsius

    @property
    def celsius(self) -> float:
        """Get temperature in Celsius."""
        return self._celsius

    @celsius.setter
    def celsius(self, value: float) -> None:
        """Set Celsius temperature (must be >= -273.15)."""
        if value < -273.15:
            raise ValueError("Temperature cannot be below -273.15 C.")
        self._celsius = float(value)

    @property
    def fahrenheit(self) -> float:
        """Get temperature in Fahrenheit."""
        return self._celsius * 1.8 + 32.0

    @fahrenheit.setter
    def fahrenheit(self, value: float) -> None:
        """Set temperature via Fahrenheit."""
        self.celsius = (value - 32.0) / 1.8


def test_temperature() -> None:
    """Test conversion, absolute zero boundary, and invalid inputs."""
    t = Temperature(100)
    assert t.fahrenheit == pytest.approx(212.0)

    t.celsius = -273.15
    assert t.fahrenheit == pytest.approx(-459.67)

    with pytest.raises(ValueError):
        t.celsius = -273.16
    with pytest.raises(ValueError):
        t.fahrenheit = -500


if __name__ == "__main__":
    t = Temperature(25)
    print(f"{t.celsius} C = {t.fahrenheit} F")
    test_temperature()
