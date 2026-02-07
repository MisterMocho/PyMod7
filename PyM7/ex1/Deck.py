"""This module implements the Deck Class"""

from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from .SpellCard import SpellCard
from .ArtifactCard import ArtifactCard
from typing import Any
import random


class Deck:
    """
    Manages a collection of Card objects with shuffling
    and drawing capabilities.
    """
    def __init__(self):
        """Initialize an empty deck."""
        self._cards: list[Card] = []

    def add_card(self, card: Card) -> None:
        """
        Adds a single card to the deck.

        Args:
            card (Card): The card instance to add.
        """
        self._cards.append(card)

    def remove_card(self, card_name: str) -> bool:
        """
        Removes the first card with the matching name.

        Args:
            card_name (str): The name of the card to remove.

        Returns:
            bool: True if a card was found and removed, False otherwise.
        """
        for card in self._cards:
            if card.get_card_info()['name'] == card_name:
                self._cards.remove(card)
                return True
        return False

    def shuffle(self) -> None:
        """Randomizes the order of cards in the deck."""
        random.shuffle(self._cards)

    def draw_card(self) -> Card:
        """
        Removes and returns the top card from the deck.

        Returns:
            Card: The card drawn from the top of the deck.

        Raises:
            IndexError: If the deck is empty.
        """
        if not self._cards:
            raise IndexError("No cards left in the deck.")
        return self._cards.pop()

    def get_deck_stats(self) -> dict[str, Any]:
        """
        Calculates statistics about the current deck composition.

        Returns:
            dict[str, Any]: A dictionary containing total count, counts by
            card type (Creature, Spell, Artifact), and average mana cost.
        """
        total_cards = len(self._cards)
        if total_cards == 0:
            return {
                "total_cards": 0,
                "creatures": 0,
                "spells": 0,
                "artifacts": 0,
                "avg_cost": 0.0
            }
        avg_cost = (sum(card.get_card_info()['cost']
                    for card in self._cards) / total_cards)
        creatures = sum(isinstance(card, CreatureCard)
                        for card in self._cards)
        spells = sum(isinstance(card, SpellCard)
                     for card in self._cards)
        artifacts = sum(isinstance(card, ArtifactCard)
                        for card in self._cards)
        return {"total_cards": total_cards, "creatures": creatures,
                "spells": spells, "artifacts": artifacts,
                "avg_cost": round(avg_cost, 1)}
