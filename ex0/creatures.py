"""Creature classes and abstract factory pattern.

Defines abstract Creature, concrete creature types, and their factories.
"""

from abc import ABC, abstractmethod


class Creature(ABC):
    """Abstract base class for all creature cards."""

    def __init__(self, name: str, creature_type: str) -> None:
        """Initialize a creature with name and type."""
        self.name = name
        self.creature_type = creature_type

    def describe(self) -> str:
        """Return a description of the creature."""
        return f"{self.name} is a {self.creature_type} type Creature"

    @abstractmethod
    def attack(self) -> str:
        """Return an attack string."""


class Flameling(Creature):
    """Fire type base creature."""

    def __init__(self) -> None:
        """Initialize Flameling."""
        super().__init__("Flameling", "Fire")

    def attack(self) -> str:
        """Return Flameling attack string."""
        return "Flameling uses Ember!"


class Pyrodon(Creature):
    """Fire/Flying type evolved creature."""

    def __init__(self) -> None:
        """Initialize Pyrodon."""
        super().__init__("Pyrodon", "Fire/Flying")

    def attack(self) -> str:
        """Return Pyrodon attack string."""
        return "Pyrodon uses Flamethrower!"


class Aquabub(Creature):
    """Water type base creature."""

    def __init__(self) -> None:
        """Initialize Aquabub."""
        super().__init__("Aquabub", "Water")

    def attack(self) -> str:
        """Return Aquabub attack string."""
        return "Aquabub uses Water Gun!"


class Torragon(Creature):
    """Water type evolved creature."""

    def __init__(self) -> None:
        """Initialize Torragon."""
        super().__init__("Torragon", "Water")

    def attack(self) -> str:
        """Return Torragon attack string."""
        return "Torragon uses Hydro Pump!"


class CreatureFactory(ABC):
    """Abstract factory for creating creature families."""

    @abstractmethod
    def create_base(self) -> Creature:
        """Create and return the base creature."""

    @abstractmethod
    def create_evolved(self) -> Creature:
        """Create and return the evolved creature."""


class FlameFactory(CreatureFactory):
    """Factory for Fire-type creatures."""

    def create_base(self) -> Creature:
        """Create a Flameling."""
        return Flameling()

    def create_evolved(self) -> Creature:
        """Create a Pyrodon."""
        return Pyrodon()


class AquaFactory(CreatureFactory):
    """Factory for Water-type creatures."""

    def create_base(self) -> Creature:
        """Create an Aquabub."""
        return Aquabub()

    def create_evolved(self) -> Creature:
        """Create a Torragon."""
        return Torragon()
