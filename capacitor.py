"""Capacitor script.

Tests creature capabilities using healing and transform factories.
"""

from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex0.creatures import Creature
from ex1.capabilities import HealCapability, TransformCapability


def test_healing(factory: HealingCreatureFactory) -> None:
    """Test a healing creature factory."""
    print("Testing Creature with healing capability")
    for label in ["base", "evolved"]:
        print(f"{label}:")
        creature: Creature = (
            factory.create_base() if label == "base" else factory.create_evolved()
        )
        print(creature.describe())
        print(creature.attack())
        heal_creature: HealCapability = creature  # type: ignore
        print(heal_creature.heal())


def test_transform(factory: TransformCreatureFactory) -> None:
    """Test a transforming creature factory."""
    print("Testing Creature with transform capability")
    for label in ["base", "evolved"]:
        print(f"{label}:")
        creature: Creature = (
            factory.create_base() if label == "base" else factory.create_evolved()
        )
        print(creature.describe())
        print(creature.attack())
        t: TransformCapability = creature  # type: ignore
        print(t.transform())
        print(creature.attack())
        print(t.revert())


test_healing(HealingCreatureFactory())
test_transform(TransformCreatureFactory())
