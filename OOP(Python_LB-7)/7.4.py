from abc import ABC, abstractmethod
import pytest

class Vehicle(ABC):
    """Abstract vehicle with max_speed property."""
    @property
    @abstractmethod
    def max_speed(self) -> float: """Maximum speed in km/h."""
    def travel_time(self, km: float) -> float:
        if km < 0: raise ValueError("Distance cannot be negative")
        return km / self.max_speed

class Car(Vehicle):
    """Passenger car."""
    @property
    def max_speed(self) -> float: return 120.0

class Bicycle(Vehicle):
    """City bicycle."""
    @property
    def max_speed(self) -> float: return 25.0

class Plane(Vehicle):
    """Commercial airplane."""
    @property
    def max_speed(self) -> float: return 800.0

if __name__ == "__main__":
    distance = 400
    fleet: list[Vehicle] = [Car(), Bicycle(), Plane()]
    for v in fleet:
        print(f"{type(v).__name__} travels {distance} km in {v.travel_time(distance):.2f} hours")

def test_vehicles_normal():
    assert Car().travel_time(240) == 2.0
    assert Bicycle().travel_time(50) == 2.0
    assert Plane().travel_time(800) == 1.0

def test_vehicle_edge_and_invalid():
    assert Car().travel_time(0) == 0.0
    with pytest.raises(ValueError): Plane().travel_time(-10)

def test_vehicle_abstract():
    with pytest.raises(TypeError):
        Vehicle()  # type: ignore
