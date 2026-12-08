# Turn-Based RPG Arena (Variant D) — OOP Final Project

**Version:** `1.1.0` (SemVer)

A turn-based RPG Arena console and library game built in Python 3 demonstrating Object-Oriented Programming principles, SOLID/GRASP design, custom collections, and GoF design patterns.

---

## Project Structure

```text
oop_rpg_game_project/
├── README.md              # Architecture, UML diagrams, patterns, usage
├── CHANGELOG.md           # SemVer release history (1.0.0 -> 1.1.0)
├── main.py                # End-to-end battle demo
├── src/
│   ├── __init__.py
│   ├── errors.py          # Custom game exception hierarchy
│   ├── models.py          # Fighters, Composition components, ArenaRoster collection
│   ├── strategies.py      # Concrete CombatStrategy implementations
│   └── services.py        # CharacterFactory, Observer, Memento, GameEngine
└── tests/
    ├── __init__.py
    └── test_game.py       # 12 unit & integration tests (unittest, including Fakes)
```

---

## How to Run

### 1. Run the Game Demo
```bash
python main.py
```

### 2. Run Automated Tests
```bash
python -m unittest discover -v
```

---

## Applied OOP Principles, SOLID & Design Patterns

1. **Encapsulation & Validation (`src/models.py`)**:
   - Private fields (`_hp`, `_mana`, `_name`, `_fighters`) exposed safely via `@property` getters and controlled mutators (`take_damage`, `spend`).
2. **Composition over Inheritance (`src/models.py`)**:
   - `Character` composes `HealthComponent`, `ManaComponent`, and `Weapon` instead of deep combinatorial inheritance.
3. **Inheritance, Abstraction & Polymorphism (`src/models.py`, `src/strategies.py`)**:
   - Abstract base class `Character` extended by `Warrior`, `Mage`, `Rogue`.
   - Abstract `CombatStrategy` polymorphically executed inside `Character.take_turn()` without `isinstance` checks.
4. **Design Patterns (`src/strategies.py`, `src/services.py`)**:
   - **Strategy (`CombatStrategy`)**: Decouples combat tactics (`MeleeAttackStrategy`, `FireballStrategy`, `DefensiveHealStrategy`) from character classes; swappable at runtime.
   - **Factory (`CharacterFactory`)**: Registry-based character creation (`register`, `create`) adhering to the Open/Closed Principle.
   - **Observer (`BattleObserver`, `BattleLogObserver`)**: Decouples game loop from logging/UI consumers.
   - **Memento (`BattleMemento`)**: Captures and restores immutable battle checkpoints without breaking encapsulation.
5. **Custom Collection & Generator (`ArenaRoster`)**:
   - Implements `__len__`, `__getitem__`, `__iter__`, plus a lazy `living()` generator.
6. **Custom Exception Hierarchy (`src/errors.py`)**:
   - `GameError` -> `InvalidCharacterError`, `PartyFullError`, `CharacterDefeatedError`.

---

## UML Class Diagram (Mermaid)

```mermaid
classDiagram
    class GameError
    class InvalidCharacterError
    class PartyFullError
    class CharacterDefeatedError
    GameError <|-- InvalidCharacterError
    GameError <|-- PartyFullError
    GameError <|-- CharacterDefeatedError

    class Weapon {
        +str name
        +int bonus_damage
    }

    class HealthComponent {
        +int max_hp
        -int _hp
        +hp() int
        +is_alive() bool
        +take_damage(amount: int)
        +heal(amount: int)
    }

    class ManaComponent {
        +int max_mana
        -int _mana
        +mana() int
        +spend(amount: int) bool
        +restore(amount: int)
    }

    class CombatStrategy {
        <<abstract>>
        +execute_turn(actor: Character, roster: ArenaRoster)* str
    }
    class MeleeAttackStrategy {
        +execute_turn(actor: Character, roster: ArenaRoster) str
    }
    class FireballStrategy {
        -int _mana_cost
        -int _spell_power
        +execute_turn(actor: Character, roster: ArenaRoster) str
    }
    class DefensiveHealStrategy {
        -int _mana_cost
        -int _heal_amount
        +execute_turn(actor: Character, roster: ArenaRoster) str
    }
    CombatStrategy <|-- MeleeAttackStrategy
    CombatStrategy <|-- FireballStrategy
    CombatStrategy <|-- DefensiveHealStrategy

    class Character {
        <<abstract>>
        -str _name
        -Team _team
        -int _base_attack
        +HealthComponent health
        +ManaComponent mana
        +Weapon weapon
        +CombatStrategy strategy
        +role()* str
        +take_turn(roster: ArenaRoster) str
    }
    class Warrior
    class Mage
    class Rogue
    Character <|-- Warrior
    Character <|-- Mage
    Character <|-- Rogue
    Character *-- HealthComponent : composition
    Character *-- ManaComponent : composition
    Character *-- Weapon : composition
    Character o-- CombatStrategy : delegates

    class ArenaRoster {
        +int max_fighters
        -list~Character~ _fighters
        +add(fighter: Character)
        +living() Iterator~Character~
        +enemies_of(actor: Character) list~Character~
    }
    ArenaRoster o-- "0..*" Character

    class CharacterFactory {
        -dict _registry
        +register(kind: str, creator)
        +create(kind: str, name: str, team: Team) Character
    }
    CharacterFactory ..> Character : creates

    class BattleObserver {
        <<interface>>
        +on_battle_event(message: str)*
    }
    class BattleLogObserver {
        +list~str~ logs
        +on_battle_event(message: str)
    }
    BattleObserver <|.. BattleLogObserver

    class BattleMemento {
        +int round_number
        +tuple fighter_states
    }

    class GameEngine {
        +ArenaRoster roster
        +int round_number
        -list~BattleObserver~ _observers
        +play_round() list~str~
        +save_checkpoint() BattleMemento
        +load_checkpoint(m: BattleMemento)
    }
    GameEngine --> ArenaRoster
    GameEngine o-- "0..*" BattleObserver
    GameEngine ..> BattleMemento : creates/restores
```

---

## UML Sequence Diagram — `GameEngine.play_round()` (Mermaid)

```mermaid
sequenceDiagram
    actor Player
    participant Engine as GameEngine
    participant Roster as ArenaRoster
    participant Fighter as Character
    participant Strategy as CombatStrategy
    participant Observer as BattleObserver

    Player->>Engine: play_round()
    Engine->>Roster: living()
    loop For each undefeated Character
        Engine->>Fighter: take_turn(roster)
        Fighter->>Strategy: execute_turn(self, roster)
        Strategy-->>Fighter: battle_msg
        Fighter-->>Engine: battle_msg
        Engine->>Observer: on_battle_event(battle_msg)
    end
    Engine-->>Player: round_events
```
