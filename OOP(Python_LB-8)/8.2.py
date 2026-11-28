import pytest


class CPU:
    """CPU component owned by Computer (composition)."""

    def __init__(self, name: str, cores: int, price: float):
        if cores <= 0 or price < 0:
            raise ValueError("Invalid CPU specs")
        self.name, self.cores, self.price = name, cores, price


class RAM:
    """RAM component owned by Computer (composition)."""

    def __init__(self, name: str, gb: int, price: float):
        if gb <= 0 or price < 0:
            raise ValueError("Invalid RAM specs")
        self.name, self.gb, self.price = name, gb, price


class Disk:
    """Disk component owned by Computer (composition)."""

    def __init__(self, name: str, capacity_gb: int, price: float):
        if capacity_gb <= 0 or price < 0:
            raise ValueError("Invalid Disk specs")
        self.name, self.capacity_gb, self.price = name, capacity_gb, price


class Computer:
    """Computer composed of CPU, RAM, and Disk (composition)."""

    def __init__(
        self,
        cpu_spec: tuple[str, int, float],
        ram_spec: tuple[str, int, float],
        disk_spec: tuple[str, int, float],
    ):
        self._cpu = CPU(*cpu_spec)
        self._ram = RAM(*ram_spec)
        self._disk = Disk(*disk_spec)

    def total_price(self) -> float:
        return self._cpu.price + self._ram.price + self._disk.price

    def spec(self) -> str:
        return (
            f"CPU: {self._cpu.name} ({self._cpu.cores} cores), "
            f"RAM: {self._ram.name} ({self._ram.gb} GB), "
            f"Disk: {self._disk.name} ({self._disk.capacity_gb} GB)"
        )


if __name__ == "__main__":
    pc = Computer(("Ryzen 7", 8, 300), ("DDR5", 32, 120), ("NVMe SSD", 1000, 90))
    print(pc.spec())
    print(f"Total price: ${pc.total_price():.2f}")


def test_computer_normal():
    pc = Computer(("i5", 6, 200), ("DDR4", 16, 60), ("SSD", 512, 50))
    assert pc.total_price() == 310
    assert "i5 (6 cores)" in pc.spec() and "16 GB" in pc.spec()


def test_computer_zero_price():
    pc = Computer(("ARM", 4, 0), ("LPDDR", 8, 0), ("eMMC", 64, 0))
    assert pc.total_price() == 0


def test_computer_invalid():
    with pytest.raises(ValueError):
        Computer(("i3", 0, 100), ("DDR4", 8, 40), ("HDD", 500, 30))
