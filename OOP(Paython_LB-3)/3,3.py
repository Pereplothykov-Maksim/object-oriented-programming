import pytest


class Person:
    """Person model with validated name, age, and adult status."""

    def __init__(self, name: str, age: int) -> None:
        """Initialize Person instance."""
        self.name = name
        self.age = age

    @property
    def name(self) -> str:
        """Get person's name."""
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        """Set stripped non-empty name."""
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def age(self) -> int:
        """Get person's age."""
        return self._age

    @age.setter
    def age(self, value: int) -> None:
        """Set age between 0 and 150."""
        if not (0 <= value <= 150):
            raise ValueError("Age must be between 0 and 150.")
        self._age = value

    @property
    def is_adult(self) -> bool:
        """Return True if age is 18 or older (read-only)."""
        return self._age >= 18


def test_person() -> None:
    """Test name trimming, age boundaries, and validation errors."""
    p = Person("  Bob  ", 18)
    assert p.name == "Bob"
    assert p.is_adult is True

    p.age = 0
    assert p.is_adult is False

    with pytest.raises(ValueError):
        Person("   ", 20)
    with pytest.raises(ValueError):
        p.age = 151
    with pytest.raises(AttributeError):
        p.is_adult = True


if __name__ == "__main__":
    p = Person("  Bob  ", 20)
    print(f"Name: '{p.name}', Age: {p.age}, Adult: {p.is_adult}")
    test_person()
 
