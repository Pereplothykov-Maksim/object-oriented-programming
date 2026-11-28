from abc import ABC, abstractmethod
from typing import Callable
import random
import pytest


class Character(ABC):
    """Abstract fighter."""

    @abstractmethod
    def attack(self) -> int:
        """Return attack damage."""


class Warrior(Character):
    """Warrior with steady damage."""

    def __init__(self, dmg: int = 15):
        self.dmg = dmg

    def attack(self) -> int:
        return self.dmg


class Mage(Character):
    """Mage spending mana."""

    def __init__(self, mana: int = 20, spell: int = 25, weak: int = 3):
        self.mana, self.spell, self.weak = mana, spell, weak

    def attack(self) -> int:
        if self.mana >= 10:
            self.mana -= 10
            return self.spell
        return self.weak


class Archer(Character):
    """Archer with external hit dice."""

    def __init__(self, dmg: int = 18, roll: Callable[[], bool] = lambda: random.random() > 0.3):
        self.dmg, self.roll = dmg, roll

    def attack(self) -> int:
        return self.dmg if self.roll() else 0


def battle(team: list[Character], hp: int) -> int:
    """Return rounds to defeat enemy with hp."""
    if hp <= 0:
        return 0
    if not team:
        raise ValueError("Empty team")
    rounds = 0
    while hp > 0:
        rounds += 1
        dmg = sum(c.attack() for c in team)
        if dmg <= 0 and rounds > 1000:
            raise RuntimeError("Zero damage")
        hp -= dmg
    return rounds


if __name__ == "__main__":
    enemy_hp = 120
    party: list[Character] = [Warrior(15), Mage(20, 30), Archer(20, lambda: True)]
    rounds_needed = battle(party, enemy_hp)
    print(f"Enemy ({enemy_hp} HP) defeated in {rounds_needed} rounds!")


def test_battle_normal():
    team = [Warrior(10), Mage(10, 20, 2), Archer(15, lambda: True)]
    assert battle(team, 70) == 2


def test_battle_edge():
    assert battle([Warrior(10), Archer(50, lambda: False)], 25) == 3
    assert battle([Warrior(10)], 0) == 0


def test_battle_invalid():
    with pytest.raises(ValueError):
        battle([], 50)
