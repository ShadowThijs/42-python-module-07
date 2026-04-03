"""Battle script.

Tests the creature factory pattern from ex0.
"""

from ex0 import CreatureFactory, FlameFactory, AquaFactory
from ex0.creatures import Creature


def test_factory(factory: CreatureFactory) -> None:
    """Test that a factory creates valid base and evolved creatures."""
    print("Testing factory")
    base: Creature = factory.create_base()
    evolved: Creature = factory.create_evolved()
    print(base.describe())
    print(base.attack())
    print(evolved.describe())
    print(evolved.attack())


def test_battle(factory1: CreatureFactory, factory2: CreatureFactory) -> None:
    """Make base creatures from two factories fight."""
    print("Testing battle")
    c1: Creature = factory1.create_base()
    c2: Creature = factory2.create_base()
    print(c1.describe())
    print("vs.")
    print(c2.describe())
    print("fight!")
    print(c1.attack())
    print(c2.attack())


flame_factory: FlameFactory = FlameFactory()
aqua_factory: AquaFactory = AquaFactory()
test_factory(flame_factory)
test_factory(aqua_factory)
test_battle(flame_factory, aqua_factory)
