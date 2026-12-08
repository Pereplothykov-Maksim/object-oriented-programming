"""Domain models, components (Composition), and ArenaRoster custom collection."""

from abc import ABC, abstractmethod
from collections.abc import Iterator
from dataclasses import dataclass, field
from enum import Enum
from typing import Protocol
from src.errors import CharacterDefeatedError, InvalidCharacterError, PartyFullError


class Team(Enum):
    """Faction affiliation in the arena."""

    HEROES = "heroes"
    MONSTERS = "monsters"


@dataclass(frozen=True)
class Weapon:
    """Immutable equipment component providing bonus attack damage."""

    name: str
    bonus_damage: int

    def __post_init__(self) -> None:
        if not self.name.strip() or self.bonus_damage < 0:
            raise InvalidCharacterError("Weapon must have a valid name and non-negative bonus damage.")


@dataclass
class HealthComponent:
    """Composition component managing character hit points."""

    max_hp: int
    _hp: int = field(init=False)

    def __post_init__(self) -> None:
        if self.max_hp <= 0:
            raise InvalidCharacterError("max_hp must be positive.")
        self._hp = self.max_hp

    @property
    def hp(self) -> int:
        return self._hp

    @property
    def is_alive(self) -> bool:
        return self._hp > 0

    def take_damage(self, amount: int) -> None:
        if amount < 0:
            raise InvalidCharacterError("Damage cannot be negative.")
        self._hp = max(0, self._hp - amount)

    def heal(self, amount: int) -> None:
        if amount < 0:
            raise InvalidCharacterError("Heal amount cannot be negative.")
        if self.is_alive:
            self._hp = min(self.max_hp, self._hp + amount)


@dataclass
class ManaComponent:
    """Composition component managing character magic energy."""

    max_mana: int
    _mana: int = field(init=False)

    def __post_init__(self) -> None:
        if self.max_mana < 0:
            raise InvalidCharacterError("max_mana cannot be negative.")
        self._mana = self.max_mana

    @property
    def mana(self) -> int:
        return self._mana

    def spend(self, amount: int) -> bool:
        if amount < 0:
            raise InvalidCharacterError("Mana cost cannot be negative.")
        if self._mana < amount:
            return False
        self._mana -= amount
        return True

    def restore(self, amount: int) -> None:
        if amount < 0:
            raise InvalidCharacterError("Restore amount cannot be negative.")
        self._mana = min(self.max_mana, self._mana + amount)


class CombatStrategy(ABC):
    """Strategy pattern interface defining character combat behavior per turn."""

    @abstractmethod
    def execute_turn(self, actor: "Character", roster: "ArenaRoster") -> str:
        """Perform one combat turn and return a battle log message."""


class BattleObserver(Protocol):
    """Observer pattern interface for battle event subscribers."""

    def on_battle_event(self, message: str) -> None:
        """Handle an emitted battle event."""


class Character(ABC):
    """Abstract base fighter combining identity, team, components, and combat strategy."""

    def __init__(
        self,
        name: str,
        team: Team,
        base_attack: int,
        health: HealthComponent,
        mana: ManaComponent,
        weapon: Weapon,
        strategy: CombatStrategy,
    ) -> None:
        if not name or not name.strip():
            raise InvalidCharacterError("Character name cannot be empty.")
        if base_attack < 0:
            raise InvalidCharacterError("Base attack cannot be negative.")
        self._name = name.strip()
        self._team = team
        self._base_attack = base_attack
        self.health = health
        self.mana = mana
        self.weapon = weapon
        self.strategy = strategy

    @property
    def name(self) -> str:
        return self._name

    @property
    def team(self) -> Team:
        return self._team

    @property
    def attack_power(self) -> int:
        return self._base_attack + self.weapon.bonus_damage

    @property
    @abstractmethod
    def role(self) -> str:
        """Return character class role title."""

    def take_turn(self, roster: "ArenaRoster") -> str:
        """Execute character turn via its assigned CombatStrategy."""
        if not self.health.is_alive:
            raise CharacterDefeatedError(f"{self.name} is defeated and cannot act.")
        return self.strategy.execute_turn(self, roster)

    def __str__(self) -> str:
        return (
            f"[{self.team.value.upper()}] {self.name} ({self.role}) | "
            f"HP: {self.health.hp}/{self.health.max_hp} | MP: {self.mana.mana}/{self.mana.max_mana} | "
            f"Weapon: {self.weapon.name}"
        )

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name={self.name!r}, team={self.team!r}, hp={self.health.hp})"


class Warrior(Character):
    """Frontline melee fighter with high durability."""

    @property
    def role(self) -> str:
        return "Warrior"


class Mage(Character):
    """Spellcaster utilizing high mana reserves."""

    @property
    def role(self) -> str:
        return "Mage"


class Rogue(Character):
    """Agile striker with fast physical attacks."""

    @property
    def role(self) -> str:
        return "Rogue"


class ArenaRoster:
    """Custom iterable collection managing arena fighters with capacity control."""

    def __init__(self, max_fighters: int = 10) -> None:
        if max_fighters <= 0:
            raise InvalidCharacterError("Arena capacity must be positive.")
        self.max_fighters = max_fighters
        self._fighters: list[Character] = []

    def add(self, fighter: Character) -> None:
        if len(self._fighters) >= self.max_fighters:
            raise PartyFullError("Arena fighter capacity exceeded.")
        self._fighters.append(fighter)

    def living(self) -> Iterator[Character]:
        """Generator yielding only undefeated fighters."""
        for fighter in self._fighters:
            if fighter.health.is_alive:
                yield fighter

    def enemies_of(self, actor: Character) -> list[Character]:
        """Return all living fighters from opposing teams."""
        return [f for f in self.living() if f.team != actor.team]

    def allies_of(self, actor: Character) -> list[Character]:
        """Return all living fighters on the same team."""
        return [f for f in self.living() if f.team == actor.team]

    def __len__(self) -> int:
        return len(self._fighters)

    def __getitem__(self, index: int) -> Character:
        return self._fighters[index]

    def __iter__(self) -> Iterator[Character]:
        return iter(self._fighters)
