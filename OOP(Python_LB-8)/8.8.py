import pytest


class Health:
    """Health component."""

    def __init__(self, hp: int):
        if hp <= 0:
            raise ValueError("HP must be positive")
        self.hp = hp


class Mover:
    """Movement component."""

    def __init__(self, speed: float):
        if speed < 0:
            raise ValueError("Speed cannot be negative")
        self.speed = speed


class Attacker:
    """Attack capability component."""

    def __init__(self, damage: int):
        if damage <= 0:
            raise ValueError("Damage must be positive")
        self.damage = damage


class Entity:
    """Game object built via composition from independent components."""

    def __init__(self, name: str, *components: object):
        self.name = name
        self._components: dict[type, object] = {type(c): c for c in components}

    def get(self, comp_type: type):
        return self._components.get(comp_type)

    def has(self, comp_type: type) -> bool:
        return comp_type in self._components


def attack(attacker: Entity, target: Entity) -> int:
    """Deal damage from attacker to target if components match."""
    atk = attacker.get(Attacker)
    hp = target.get(Health)
    if atk is None or hp is None:
        raise TypeError("Attacker needs Attacker component and target needs Health")
    hp.hp = max(0, hp.hp - atk.damage)
    return hp.hp


if __name__ == "__main__":
    orc = Entity("Orc", Health(100), Mover(5.0), Attacker(15))
    tower = Entity("Tower", Health(250), Attacker(30))
    rock = Entity("Rock", Health(500))

    remaining = attack(tower, orc)
    print(f"{tower.name} hits {orc.name}! Remaining HP: {remaining}")


def test_component_attack_normal():
    orc = Entity("Orc", Health(50), Mover(4), Attacker(10))
    tower = Entity("Tower", Health(100), Attacker(25))
    assert attack(tower, orc) == 25
    assert attack(tower, orc) == 0


def test_component_rock_cannot_attack():
    rock = Entity("Rock", Health(100))
    orc = Entity("Orc", Health(50), Mover(4), Attacker(10))
    assert attack(orc, rock) == 90
    with pytest.raises(TypeError):
        attack(rock, orc)


def test_component_mover_cannot_be_attacked():
    ghost = Entity("Ghost", Mover(10))
    orc = Entity("Orc", Health(50), Mover(4), Attacker(10))
    with pytest.raises(TypeError):
        attack(orc, ghost)
