"""Creature capabilities and capability-based creatures.

Defines HealCapability, TransformCapability, and creatures with each.
"""

from abc import abstractmethod

from ex0.creatures import Creature, CreatureFactory


class HealCapability:
    """Abstract mixin for creatures with healing ability."""

    @abstractmethod
    def heal(self) -> str:
        """Return a heal action string."""


class TransformCapability:
    """Abstract mixin for creatures with transform ability."""

    def __init__(self) -> None:
        """Initialize transform state."""
        self._transformed: bool = False

    @abstractmethod
    def transform(self) -> str:
        """Transform the creature and return a string."""

    @abstractmethod
    def revert(self) -> str:
        """Revert the creature and return a string."""


class Sproutling(Creature, HealCapability):
    """Grass type base creature with heal capability."""

    def __init__(self) -> None:
        """Initialize Sproutling."""
        super().__init__("Sproutling", "Grass")

    def attack(self) -> str:
        """Return Sproutling attack string."""
        return "Sproutling uses Vine Whip!"

    def heal(self) -> str:
        """Return Sproutling heal string."""
        return "Sproutling heals itself for a small amount"


class Bloomelle(Creature, HealCapability):
    """Grass/Fairy type evolved creature with heal capability."""

    def __init__(self) -> None:
        """Initialize Bloomelle."""
        super().__init__("Bloomelle", "Grass/Fairy")

    def attack(self) -> str:
        """Return Bloomelle attack string."""
        return "Bloomelle uses Petal Dance!"

    def heal(self) -> str:
        """Return Bloomelle heal string."""
        return "Bloomelle heals itself and others for a large amount"


class Shiftling(Creature, TransformCapability):
    """Normal type base creature with transform capability."""

    def __init__(self) -> None:
        """Initialize Shiftling."""
        Creature.__init__(self, "Shiftling", "Normal")
        TransformCapability.__init__(self)

    def attack(self) -> str:
        """Return Shiftling attack string based on transform state."""
        if (self._transformed):
            return "Shiftling performs a boosted strike!"
        return "Shiftling attacks normally."

    def transform(self) -> str:
        """Transform Shiftling."""
        self._transformed = True
        return "Shiftling shifts into a sharper form!"

    def revert(self) -> str:
        """Revert Shiftling."""
        self._transformed = False
        return "Shiftling returns to normal."


class Morphagon(Creature, TransformCapability):
    """Normal/Dragon type evolved creature with transform capability."""

    def __init__(self) -> None:
        """Initialize Morphagon."""
        Creature.__init__(self, "Morphagon", "Normal/Dragon")
        TransformCapability.__init__(self)

    def attack(self) -> str:
        """Return Morphagon attack string based on transform state."""
        if (self._transformed):
            return "Morphagon unleashes a devastating morph strike!"
        return "Morphagon attacks normally."

    def transform(self) -> str:
        """Transform Morphagon."""
        self._transformed = True
        return "Morphagon morphs into a dragonic battle form!"

    def revert(self) -> str:
        """Revert Morphagon."""
        self._transformed = False
        return "Morphagon stabilizes its form."


class HealingCreatureFactory(CreatureFactory):
    """Factory for healing-capable creatures."""

    def create_base(self) -> Creature:
        """Create a Sproutling."""
        return Sproutling()

    def create_evolved(self) -> Creature:
        """Create a Bloomelle."""
        return Bloomelle()


class TransformCreatureFactory(CreatureFactory):
    """Factory for transform-capable creatures."""

    def create_base(self) -> Creature:
        """Create a Shiftling."""
        return Shiftling()

    def create_evolved(self) -> Creature:
        """Create a Morphagon."""
        return Morphagon()
