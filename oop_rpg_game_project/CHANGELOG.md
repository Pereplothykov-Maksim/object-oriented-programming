# Changelog

All notable changes to the Turn-Based RPG Arena project are documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com) and [Semantic Versioning](https://semver.org).

## - 2026-12-08
### Added
- `BattleMemento` checkpoint saving and loading (`save_checkpoint`, `load_checkpoint`) in `GameEngine`.
- `DefensiveHealStrategy` and `cleric` character preset in `CharacterFactory`.
- `FakeBattleObserver` unit tests covering Memento rollback and runtime strategy switching.

## - 2026-12-01
### Added
- Core domain models (`Character`, `Warrior`, `Mage`, `Rogue`, `Team`).
- Composition components (`HealthComponent`, `ManaComponent`, `Weapon`) with `@property` validation.
- `ArenaRoster` custom collection (`__iter__`, `__len__`, `__getitem__`, `living()` generator).
- Design patterns: **Factory** (`CharacterFactory`), **Strategy** (`MeleeAttackStrategy`, `FireballStrategy`), **Observer** (`BattleObserver`, `BattleLogObserver`).
- Custom exception hierarchy (`GameError`, `InvalidCharacterError`, `PartyFullError`, `CharacterDefeatedError`).
