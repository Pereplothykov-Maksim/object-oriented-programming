"""Unit and integration tests for the Turn-Based RPG Arena Game (12 tests)."""

import unittest
from src.errors import CharacterDefeatedError, InvalidCharacterError, PartyFullError
from src.models import (
    ArenaRoster,
    Character,
    CombatStrategy,
    HealthComponent,
    ManaComponent,
    Team,
    Warrior,
    Weapon,
)
from src.services import CharacterFactory, GameEngine
from src.strategies import DefensiveHealStrategy, FireballStrategy


class FakeBattleObserver:
    """Fake test double verifying Observer notifications."""

    def __init__(self) -> None:
        self.messages: list[str] = []

    def on_battle_event(self, message: str) -> None:
        self.messages.append(message)


class TestRPGArenaGame(unittest.TestCase):
    """Test suite covering models, composition, patterns, exceptions, and edge cases."""

    def test_components_health_mana_and_weapon(self) -> None:
        hp = HealthComponent(80)
        hp.take_damage(30)
        self.assertEqual(hp.hp, 50)
        hp.heal(100)
        self.assertEqual(hp.hp, 80)

        mp = ManaComponent(40)
        self.assertTrue(mp.spend(25))
        self.assertFalse(mp.spend(20))
        self.assertEqual(mp.mana, 15)

        sword = Weapon("Excalibur", 25)
        self.assertEqual(sword.bonus_damage, 25)

    def test_invalid_character_and_component_errors(self) -> None:
        with self.assertRaises(InvalidCharacterError):
            HealthComponent(0)
        with self.assertRaises(InvalidCharacterError):
            ManaComponent(-5)
        with self.assertRaises(InvalidCharacterError):
            Weapon("", 10)
        with self.assertRaises(InvalidCharacterError):
            CharacterFactory().create("necromancer", "X", Team.MONSTERS)

    def test_factory_creates_polymorphic_characters(self) -> None:
        factory = CharacterFactory()
        hero = factory.create("warrior", "Arthur", Team.HEROES)
        mage = factory.create("mage", "Merlin", Team.HEROES)
        self.assertIsInstance(hero, Warrior)
        self.assertEqual(hero.attack_power, 25)
        self.assertEqual(mage.role, "Mage")

    def test_open_closed_extension_new_class_and_strategy(self) -> None:
        class Paladin(Character):
            @property
            def role(self) -> str:
                return "Paladin"

        class HolySmiteStrategy(CombatStrategy):
            def execute_turn(self, actor: Character, roster: ArenaRoster) -> str:
                enemy = roster.enemies_of(actor)[0]
                enemy.health.take_damage(40)
                return f"{actor.name} smites {enemy.name}!"

        factory = CharacterFactory()
        factory.register(
            "paladin",
            lambda name, team: Paladin(
                name, team, 12, HealthComponent(110), ManaComponent(40), Weapon("Warhammer", 10), HolySmiteStrategy()
            ),
        )
        roster = ArenaRoster()
        paladin = factory.create("paladin", "Uther", Team.HEROES)
        goblin = factory.create("rogue", "Grik", Team.MONSTERS)
        roster.add(paladin)
        roster.add(goblin)

        events = GameEngine(roster).play_round()
        self.assertEqual(goblin.health.hp, 35)
        self.assertIn("Uther smites Grik!", events[0])

    def test_arena_roster_collection_and_capacity(self) -> None:
        roster = ArenaRoster(max_fighters=2)
        factory = CharacterFactory()
        f1 = factory.create("warrior", "A", Team.HEROES)
        f2 = factory.create("rogue", "B", Team.MONSTERS)
        roster.add(f1)
        roster.add(f2)

        self.assertEqual(len(roster), 2)
        self.assertIs(roster[0], f1)
        self.assertEqual(list(roster), [f1, f2])

        with self.assertRaises(PartyFullError):
            roster.add(factory.create("mage", "C", Team.HEROES))

    def test_defeated_character_raises_error(self) -> None:
        factory = CharacterFactory()
        hero = factory.create("warrior", "Fallen", Team.HEROES)
        hero.health.take_damage(100)
        with self.assertRaises(CharacterDefeatedError):
            hero.take_turn(ArenaRoster())

    def test_observer_receives_battle_events(self) -> None:
        factory = CharacterFactory()
        roster = ArenaRoster()
        roster.add(factory.create("warrior", "Leon", Team.HEROES))
        roster.add(factory.create("rogue", "Orc", Team.MONSTERS))

        fake_obs = FakeBattleObserver()
        engine = GameEngine(roster, observers=[fake_obs])
        engine.play_round()

        self.assertEqual(len(fake_obs.messages), 2)
        self.assertIn("Leon strikes Orc", fake_obs.messages[0])

    def test_fireball_and_mana_meditation(self) -> None:
        factory = CharacterFactory()
        roster = ArenaRoster()
        mage = factory.create("mage", "Jaina", Team.HEROES)
        monster = factory.create("warrior", "Ogre", Team.MONSTERS)
        mage.strategy = FireballStrategy(mana_cost=50, spell_power=20)
        roster.add(mage)
        roster.add(monster)

        engine = GameEngine(roster)
        engine.play_round()
        self.assertEqual(mage.mana.mana, 10)
        engine.play_round()
        self.assertEqual(mage.mana.mana, 25)

    def test_defensive_heal_strategy(self) -> None:
        factory = CharacterFactory()
        roster = ArenaRoster()
        warrior = factory.create("warrior", "Tank", Team.HEROES)
        cleric = factory.create("cleric", "Mercy", Team.HEROES)
        warrior.health.take_damage(40)
        cleric.strategy = DefensiveHealStrategy(mana_cost=10, heal_amount=30)
        roster.add(warrior)
        roster.add(cleric)

        cleric.take_turn(roster)
        self.assertEqual(warrior.health.hp, 90)

    def test_memento_save_and_restore_checkpoint(self) -> None:
        factory = CharacterFactory()
        roster = ArenaRoster()
        hero = factory.create("warrior", "Knight", Team.HEROES)
        monster = factory.create("rogue", "Goblin", Team.MONSTERS)
        roster.add(hero)
        roster.add(monster)

        engine = GameEngine(roster)
        checkpoint = engine.save_checkpoint()

        engine.play_round()
        self.assertEqual(engine.round_number, 1)
        self.assertLess(monster.health.hp, 75)

        engine.load_checkpoint(checkpoint)
        self.assertEqual(engine.round_number, 0)
        self.assertEqual(monster.health.hp, 75)

    def test_runtime_strategy_swap(self) -> None:
        factory = CharacterFactory()
        roster = ArenaRoster()
        hero = factory.create("warrior", "Versatile", Team.HEROES)
        hero.health.take_damage(30)
        hero.mana.restore(20)
        hero.strategy = DefensiveHealStrategy(mana_cost=10, heal_amount=20)
        roster.add(hero)

        hero.take_turn(roster)
        self.assertEqual(hero.health.hp, 90)

    def test_winner_detection(self) -> None:
        factory = CharacterFactory()
        roster = ArenaRoster()
        hero = factory.create("warrior", "Champion", Team.HEROES)
        goblin = factory.create("rogue", "Weakling", Team.MONSTERS)
        goblin.health.take_damage(60)
        roster.add(hero)
        roster.add(goblin)

        engine = GameEngine(roster)
        engine.play_round()
        self.assertEqual(engine.winner(), Team.HEROES)


if __name__ == "__main__":
    unittest.main()
