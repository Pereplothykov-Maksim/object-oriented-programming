import pytest

class Item:
    """Base game item."""
    def __init__(self, name: str, weight: float):
        if not name or weight < 0: raise ValueError("Invalid item")
        self.name, self.weight = name, weight

class Weapon(Item):
    """Weapon with damage stat."""
    def __init__(self, name: str, weight: float, damage: int):
        super().__init__(name, weight)
        if damage < 0: raise ValueError("Negative damage")
        self.damage = damage

class Potion(Item):
    """Healing potion."""
    def __init__(self, name: str, weight: float, heal: int):
        super().__init__(name, weight)
        self.heal = heal

class Armor(Item):
    """Protective armor."""
    def __init__(self, name: str, weight: float, defense: int):
        super().__init__(name, weight)
        self.defense = defense

class Inventory:
    """Player inventory managing items."""
    def __init__(self): self.items: list[Item] = []
    def add(self, item: Item) -> None: self.items.append(item)
    def total_weight(self) -> float: return sum(i.weight for i in self.items)
    def of_type(self, cls: type) -> list[Item]: return [i for i in self.items if isinstance(i, cls)]
    def strongest_weapon(self) -> Weapon | None:
        weapons = self.of_type(Weapon)
        return max(weapons, key=lambda w: w.damage, default=None)

if __name__ == "__main__":
    inv = Inventory()
    inv.add(Weapon("Dagger", 1.5, 15))
    inv.add(Weapon("Greatsword", 6.0, 45))
    inv.add(Potion("Health Potion", 0.5, 50))
    print("Total weight:", inv.total_weight())
    print("Strongest weapon:", inv.strongest_weapon().name)

def test_5_10():
    inv = Inventory()
    assert inv.total_weight() == 0 and inv.strongest_weapon() is None
    w1, w2, p = Weapon("Axe", 3, 20), Weapon("Bow", 2, 25), Potion("Mana", 0.5, 30)
    inv.add(w1); inv.add(w2); inv.add(p)
    assert isinstance(w1, Item) and inv.strongest_weapon() == w2 and len(inv.of_type(Weapon)) == 2
    with pytest.raises(ValueError): Weapon("Broken", -1, 10)
