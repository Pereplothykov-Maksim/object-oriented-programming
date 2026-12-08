"""Entry point demonstrating the Turn-Based RPG Arena Game."""

from src.models import ArenaRoster, Team
from src.services import BattleLogObserver, CharacterFactory, GameEngine


def main() -> None:
    factory = CharacterFactory()
    arena = ArenaRoster(max_fighters=6)

    arena.add(factory.create("warrior", "Arthur", Team.HEROES))
    arena.add(factory.create("mage", "Merlin", Team.HEROES))
    arena.add(factory.create("rogue", "Shadowfang", Team.MONSTERS))
    arena.add(factory.create("warrior", "Grommash", Team.MONSTERS))

    logger = BattleLogObserver()
    engine = GameEngine(arena, observers=[logger])

    print("=== Arena Lineup ===")
    for fighter in engine.roster:
        print(" ", fighter)

    checkpoint = engine.save_checkpoint()

    print("\n=== Battle Begins (2 Rounds) ===")
    for _ in range(2):
        for event in engine.play_round():
            print(" ", event)
        if engine.winner():
            break

    print("\n=== Restoring Memento Checkpoint ===")
    engine.load_checkpoint(checkpoint)
    print(f"Restored to Round {engine.round_number}:")
    for fighter in engine.roster:
        print(" ", fighter)


if __name__ == "__main__":
    main()
