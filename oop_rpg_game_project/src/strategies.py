"""Concrete CombatStrategy implementations (Strategy Pattern)."""
from src.models import ArenaRoster, Character, CombatStrategy


class MeleeAttackStrategy(CombatStrategy):
    """Physical attack targeting the weakest living enemy."""

    def execute_turn(self, actor: Character, roster: ArenaRoster) -> str:
        enemies = roster.enemies_of(actor)
        if not enemies:
            return f"{actor.name} stands victorious (no enemies left)."
        target = min(enemies, key=lambda c: c.health.hp)
        dmg = actor.attack_power
        target.health.take_damage(dmg)
        outcome = "DEFEATED!" if not target.health.is_alive else f"{target.health.hp} HP left"
        return f"{actor.name} strikes {target.name} with {actor.weapon.name} for {dmg} dmg -> {outcome}"


class FireballStrategy(CombatStrategy):
    """Magic attack dealing heavy spell damage; meditates if mana is insufficient."""

    def __init__(self, mana_cost: int = 20, spell_power: int = 35) -> None:
        self._mana_cost = mana_cost
        self._spell_power = spell_power

    def execute_turn(self, actor: Character, roster: ArenaRoster) -> str:
        enemies = roster.enemies_of(actor)
        if not enemies:
            return f"{actor.name} lowers their staff (no enemies left)."
        if not actor.mana.spend(self._mana_cost):
            actor.mana.restore(15)
            return f"{actor.name} is out of mana and meditates (+15 MP, total={actor.mana.mana})"
        target = enemies[0]
        dmg = self._spell_power + actor.weapon.bonus_damage
        target.health.take_damage(dmg)
        outcome = "DEFEATED!" if not target.health.is_alive else f"{target.health.hp} HP left"
        return f"{actor.name} casts Fireball at {target.name} for {dmg} dmg -> {outcome}"


class DefensiveHealStrategy(CombatStrategy):
    """Support tactic healing the most injured ally."""

    def __init__(self, mana_cost: int = 15, heal_amount: int = 25) -> None:
        self._mana_cost = mana_cost
        self._heal_amount = heal_amount

    def execute_turn(self, actor: Character, roster: ArenaRoster) -> str:
        allies = roster.allies_of(actor)
        if not actor.mana.spend(self._mana_cost):
            actor.mana.restore(10)
            return f"{actor.name} lacks mana to heal and recovers (+10 MP)"
        patient = min(allies, key=lambda c: c.health.hp)
        patient.health.heal(self._heal_amount)
        return f"{actor.name} heals {patient.name} for +{self._heal_amount} HP (now {patient.health.hp})"
