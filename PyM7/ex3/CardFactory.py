"""
Module that serves as blueprint for other themed factories and enforces
specific methods to be followed.
"""
from abc import ABC, abstractmethod
from ex0.Card import Card
from typing import Any


class CardFactory(ABC):
    """
    The abstract base class for a Card Factory.

    This interface defines the contract for creating different types of game
    cards (Creatures, Spells, Artifacts) and generating entire decks.
    Concrete implementations (like FantasyCardFactory) must implement
    these methods to produce specific families of cards.
    """
    @abstractmethod
    def create_creature(self, name_or_power: str | int | None = None) -> Card:
        """
        Create a Creature card.

        Args:
            name_or_power (str | int | None):
            The specific name of the creature to create, OR the mana cost
            (power level) to target If None, a random creature is created.

        Returns:
            Card: A new instance of a Creature card.
        """
        pass

    @abstractmethod
    def create_spell(self, name_or_power: str | int | None = None) -> Card:
        """
        Create a Spell card.

        Args:
            name_or_power (str | int | None):
            The specific name of the spell to create, OR the mana cost
            (power level) to target.
            If None, a random spell is created.

        Returns:
            Card: A new instance of a Spell card.
        """
        pass

    @abstractmethod
    def create_artifact(self, name_or_power: str | int | None = None) -> Card:
        """
        Create an Artifact card.

        Args:
            name_or_power (str | int | None):
            The specific name of the artifact to create, OR the mana cost
            (power level) to target.
            If None, a random artifact is created.

        Returns:
            Card: A new instance of an Artifact card.
        """
        pass

    @abstractmethod
    def create_themed_deck(self, size: int) -> dict[str, Any]:
        """
        Generate a complete deck of cards following a specific theme
        or distribution.

        Args:
            size (int): The number of cards to include in the deck.

        Returns:
            dict[str, Any]: A dictionary containing the deck metadata
            (e.g., 'deck_name') and the list of 'cards'.
        """
        pass

    @abstractmethod
    def get_supported_types(self) -> dict[str, Any]:
        """
        Retrieve a catalog of all card types supported by this factory.

        Returns:
            dict[str, Any]: A dictionary listing available creatures, spells,
            and artifacts (e.g., {'creatures': ['Dragon', 'Goblin']}).
        """
        pass
