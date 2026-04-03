"""Battle strategies for the tournament.

Defines abstract BattleStrategy and three concrete implementations.
"""

from abc import ABC, abstractmethod

from ex0.creatures import Creature
from ex1.capabilities import HealCapability, TransformCapability


class BattleStrategy(ABC):
    """Abstract base class for battle strategies."""

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        """Return True if the strategy is valid for this creature."""

    @abstractmethod
    def act(self, creature: Creature) -> None:
        """Execute the strategy's actions for this creature."""


class NormalStrategy(BattleStrategy):
    """Basic strategy suitable for any creature."""

    def is_valid(self, creature: Creature) -> bool:
        """Return True always - works for any creature."""
        return True

    def act(self, creature: Creature) -> None:
        """Execute a normal attack."""
        if (not self.is_valid(creature)):
            raise ValueError(f"Invalid Creature '{creature.name}' for this normal strategy")
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    """Aggressive strategy suitable only for transforming creatures."""

    def is_valid(self, creature: Creature) -> bool:
        """Return True only if creature has transform capability."""
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        """Transform, attack boosted, then revert."""
        if (not self.is_valid(creature)):
            raise ValueError(
                f"Invalid Creature '{creature.name}' for this aggressive strategy"
            )
        transform_creature: TransformCapability = creature  # type: ignore
        print(transform_creature.transform())
        print(creature.attack())
        print(transform_creature.revert())


class DefensiveStrategy(BattleStrategy):
    """Defensive strategy suitable only for healing creatures."""

    def is_valid(self, creature: Creature) -> bool:
        """Return True only if creature has heal capability."""
        return isinstance(creature, HealCapability)

    def act(self, creature: Creature) -> None:
        """Attack then heal."""
        if (not self.is_valid(creature)):
            raise ValueError(
                f"Invalid Creature '{creature.name}' for this defensive strategy"
            )
        print(creature.attack())
        heal_creature: HealCapability = creature  # type: ignore
        print(heal_creature.heal())
