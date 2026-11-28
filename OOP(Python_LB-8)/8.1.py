import pytest


class Engine:
    """Engine part owned by Car (composition)."""

    def __init__(self, power: int):
        if power <= 0:
            raise ValueError("Power must be positive")
        self._power = power
        self._running = False

    @property
    def power(self) -> int:
        return self._power

    @property
    def is_running(self) -> bool:
        return self._running

    def start(self) -> None:
        self._running = True

    def stop(self) -> None:
        self._running = False


class Car:
    """Car owning an Engine instance (composition)."""

    def __init__(self, model: str, power: int):
        self.model = model
        self._engine = Engine(power)
        self._mileage = 0.0

    @property
    def mileage(self) -> float:
        return self._mileage

    @property
    def is_running(self) -> bool:
        return self._engine.is_running

    def start(self) -> None:
        self._engine.start()

    def stop(self) -> None:
        self._engine.stop()

    def drive(self, km: float) -> float:
        if km < 0:
            raise ValueError("Distance cannot be negative")
        if not self._engine.is_running:
            raise RuntimeError("Cannot drive with stopped engine")
        self._mileage += km
        return self._mileage


if __name__ == "__main__":
    car = Car("Sedan", 150)
    car.start()
    car.drive(45.5)
    print(f"{car.model} driven {car.mileage} km, running={car.is_running}")


def test_car_drive_normal():
    car = Car("Coupe", 200)
    car.start()
    assert car.drive(10) == 10
    assert car.drive(0) == 10
    car.stop()
    assert not car.is_running


def test_car_drive_stopped_error():
    car = Car("SUV", 180)
    with pytest.raises(RuntimeError):
        car.drive(5)


def test_car_invalid_values():
    with pytest.raises(ValueError):
        Car("Bad", 0)
    car = Car("Hatch", 100)
    car.start()
    with pytest.raises(ValueError):
        car.drive(-1)
