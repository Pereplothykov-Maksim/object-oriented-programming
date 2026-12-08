"""Factory, Memento, Observer Logger, and GameEngine orchestrator."""

from collections.abc import Callable
from dataclasses import dataclass
from src.errors import InvalidCharacterError
from src.models import (
    ArenaRoster,
    BattleObserver,
    Character,
    HealthComponent,
    Mage,
    ManaComponent,
    Rogue,
    Team,
    Warrior,
    Weapon,
)
from src.strategies import DefensiveHealStrategy, FireballStrategy, MeleeAttackStrategy


class CharacterFactory:
    """Factory pattern with extensible registry for creating RPG characters."""

    def __init__(self) -> None:
        self._registry: dict[str, Callable[[str, Team], Character]] = {}
        self.register(
            "warrior",
            lambda name, team: Warrior(
                name, team, 15, HealthComponent(100), ManaComponent(20), Weapon("Iron Sword", 10), MeleeAttackStrategy()
            ),
        )
        self.register(
            "mage",
            lambda name, team: Mage(
                name, team, 5, HealthComponent(65), ManaComponent(60), Weapon("Oak Staff", 8), FireballStrategy(20, 30)
            ),
        )
        self.register(
            "rogue",
            lambda name, team: Rogue(
                name, team, 18, HealthComponent(75), ManaComponent(30), Weapon("Twin Daggers", 12), MeleeAttackStrategy()
            ),
        )
        self.register(
            "cleric",
            lambda name, team: Mage(
                name, team, 6, HealthComponent(70), ManaComponent(50), Weapon("Sacred Mace", 5), DefensiveHealStrategy(15, 25)
            ),
        )

    def register(self, kind: str, creator: Callable[[str, Team], Character]) -> None:
        self._registry[kind.lower()] = creator

    def create(self, kind: str, name: str, team: Team) -> Character:
        creator = self._registry.get(kind.lower())
        if creator is None:
            raise InvalidCharacterError(f"Unknown character class: {kind!r}")
        return creator(name, team)


@dataclass(frozen=True)
class BattleMemento:
    """Memento pattern snapshot capturing round number and fighter stats."""

    round_number: int
    fighter_states: tuple[tuple[str, int, int], ...]


class BattleLogObserver:
    """Concrete Observer recording battle events into memory."""

    def __init__(self) -> None:
        self.logs: list[str] = []

    def on_battle_event(self, message: str) -> None:
        self.logs.append(message)


class GameEngine:
    """Orchestrates turn-based combat rounds, observer notifications, and Memento checkpoints."""

    def __init__(self, roster: ArenaRoster, observers: list[BattleObserver] | None = None) -> None:
        self.roster = roster
        self.round_number = 0
        self._observers: list[BattleObserver] = list(observers) if observers else []

    def attach(self, observer: BattleObserver) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def _emit(self, message: str) -> None:
        for obs in self._observers:
            obs.on_battle_event(message)

    def play_round(self) -> list[str]:
        """Execute one full combat round where each living fighter takes a turn."""
        self.round_number += 1
        round_events: list[str] = []
        for fighter in list(self.roster.living()):
            if not fighter.health.is_alive:
                continue
            if self.winner() is not None:
                break
            msg = f"[Round {self.round_number}] {fighter.take_turn(self.roster)}"
            round_events.append(msg)
            self._emit(msg)
        return round_events

    def winner(self) -> Team | None:
        """Return winning Team if only one faction remains alive, else None."""
        active_teams = {f.team for f in self.roster.living()}
        if len(active_teams) == 1:
            return next(iter(active_teams))
        return None

    def save_checkpoint(self) -> BattleMemento:
        """Create an immutable Memento snapshot of current fighter HP and Mana."""
        states = tuple((f.name, f.health.hp, f.mana.mana) for f in self.roster)
        return BattleMemento(self.round_number, states)

    def load_checkpoint(self, memento: BattleMemento) -> None:
        """Restore fighter HP and Mana from a saved BattleMemento."""
        self.round_number = memento.round_number
        state_map = {name: (hp, mp) for name, hp, mp in memento.fighter_states}
        for fighter in self.roster:
            if fighter.name in state_map:
                target_hp, target_mp = state_map[fighter.name]
                fighter.health._hp = target_hp
                fighter.mana._mana = target_mp
