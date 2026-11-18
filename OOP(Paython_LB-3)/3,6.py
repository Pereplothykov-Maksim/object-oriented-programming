import pytest


class Thermostat:
    """Thermostat that clamps target temperature within [min_t, max_t]."""

    def __init__(self, min_t: float, max_t: float, target: float) -> None:
        """Initialize bounds and target temperature."""
        if min_t > max_t:
            raise ValueError("min_t cannot exceed max_t.")
        self._min_t = float(min_t)
        self._max_t = float(max_t)
        self.target = target

    @property
    def target(self) -> float:
        """Get target temperature."""
        return self._target

    @target.setter
    def target(self, value: float) -> None:
        """Clamp target temperature to [min_t, max_t]."""
        self._target = max(self._min_t, min(self._max_t, float(value)))

    def heating_needed(self, current: float) -> bool:
        """Return True if current temperature is below target."""
        return current < self._target


def test_thermostat() -> None:
    """Test clamping behavior, heating check, and invalid bounds."""
    t = Thermostat(15.0, 25.0, 20.0)
    assert t.heating_needed(19.9) is True

    t.target = 30.0
    assert t.target == 25.0
    t.target = 10.0
    assert t.target == 15.0

    with pytest.raises(ValueError):
        Thermostat(25.0, 15.0, 20.0)


if __name__ == "__main__":
    t = Thermostat(15.0, 25.0, 30.0)
    print(f"Clamped target: {t.target}, Heating needed at 20C: {t.heating_needed(20.0)}")
    test_thermostat()

