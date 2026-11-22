import pytest

class AnimalMove:
    """Base movement terminator for cooperative super()."""
    def move(self) -> list[str]: return []

class Flyer(AnimalMove):
    """Flying capability."""
    def move(self) -> list[str]: return ["fly"] + super().move()

class Swimmer(AnimalMove):
    """Swimming capability."""
    def move(self) -> list[str]: return ["swim"] + super().move()

class Walker(AnimalMove):
    """Walking capability."""
    def move(self) -> list[str]: return ["walk"] + super().move()

class Duck(Flyer, Swimmer, Walker):
    """Duck combining all movement types."""
    def __init__(self, name: str):
        super().__init__()
        self.name = name
    def move(self) -> list[str]: return super().move()

if __name__ == "__main__":
    d = Duck("Donald")
    print("MRO:", [c.__name__ for c in Duck.__mro__])
    print("Duck moves:", d.move())

def test_5_7():
    d = Duck("Daffy")
    assert isinstance(d, Flyer) and isinstance(d, Swimmer) and isinstance(d, Walker)
    assert d.move() == ["fly", "swim", "walk"]
    assert Duck.__mro__[1:4] == (Flyer, Swimmer, Walker)
