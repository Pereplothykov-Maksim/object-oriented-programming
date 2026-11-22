import pytest

class Animal:
    """Base animal class."""
    def __init__(self, name: str):
        if not name.strip(): raise ValueError("Empty name")
        self.name = name.strip()
    def speak(self) -> str: raise NotImplementedError
    def intro(self) -> str: return f"I am {self.name}, I say: {self.speak()}"

class Dog(Animal):
    """Dog subclass."""
    def __init__(self, name: str): super().__init__(name)
    def speak(self) -> str: return "Woof!"

class Cat(Animal):
    """Cat subclass."""
    def __init__(self, name: str): super().__init__(name)
    def speak(self) -> str: return "Meow!"

class Cow(Animal):
    """Cow subclass."""
    def __init__(self, name: str): super().__init__(name)
    def speak(self) -> str: return "Moo!"

if __name__ == "__main__":
    for a in [Dog("Rex"), Cat("Misty"), Cow("Bessie")]:
        print(a.intro())

def test_5_1():
    d, c = Dog("Rex"), Cat("  Luna  ")
    assert isinstance(d, Animal) and d.intro() == "I am Rex, I say: Woof!"
    assert c.name == "Luna" and c.speak() == "Meow!"
    with pytest.raises(ValueError): Cow("   ")
