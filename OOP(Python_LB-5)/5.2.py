import pytest

class Vehicle:
    """Base vehicle class."""
    def __init__(self, brand: str, speed: float):
        if not brand or speed < 0: raise ValueError("Invalid brand or speed")
        self.brand, self.speed = brand, speed
    def wheels(self) -> int: return 0
    def describe(self) -> str: return f"{self.brand} ({self.speed} km/h, {self.wheels()} wheels)"

class Car(Vehicle):
    """Car with 4 wheels."""
    def __init__(self, brand: str, speed: float): super().__init__(brand, speed)
    def wheels(self) -> int: return 4
    def describe(self) -> str: return f"Car: {super().describe()}"

class Bike(Vehicle):
    """Bike with 2 wheels."""
    def __init__(self, brand: str, speed: float): super().__init__(brand, speed)
    def wheels(self) -> int: return 2
    def describe(self) -> str: return f"Bike: {super().describe()}"

class Truck(Vehicle):
    """Truck with 6 wheels and payload capacity."""
    def __init__(self, brand: str, speed: float, capacity: float):
        super().__init__(brand, speed)
        if capacity <= 0: raise ValueError("Capacity must be > 0")
        self.capacity = capacity
    def wheels(self) -> int: return 6
    def describe(self) -> str: return f"Truck: {super().describe()}, capacity {self.capacity}t"

if __name__ == "__main__":
    for v in [Car("Audi", 200), Bike("Trek", 35), Truck("MAN", 90, 18)]:
        print(v.describe())

def test_5_2():
    t = Truck("Volvo", 80, 15)
    assert isinstance(t, Vehicle) and "capacity 15t" in t.describe()
    assert Car("Ford", 0).speed == 0
    with pytest.raises(ValueError): Bike("BMX", -10)
