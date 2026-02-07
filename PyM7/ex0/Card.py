"""This Module defines the Card ABC for all the cards"""

from abc import ABC, abstractmethod
from typing import Any


class Card(ABC):
    """
    This class establishes the methods and basic card attributes necessary
    for all cards to implement.
    """
    def __init__(self, name: str, cost: int, rarity: str):
        """Blueprint for Cards to follow, and ensures cost cant be negative"""
        self._name = name
        self._cost = cost
        self._rarity = rarity
        if cost < 0:
            raise ValueError("Card Cost can't be negative.")

    @abstractmethod
    def play(self, game_state: dict[str, Any]) -> dict[str, Any]:
        """Abstract method that ensures all cards can be played"""
        return (
            {"card_played": self._name, "mana_used": self._cost}
        )

    def get_card_info(self) -> dict[str, Any]:
        """Public method to get private information about the cards"""
        card_type = self.__class__.__name__.replace("Card", "")
        return (
            {"name": self._name, "cost": self._cost, "rarity": self._rarity,
             "type": card_type}
        )

    def is_playable(self, available_mana: int) -> bool:
        """Function that validates if enough mana is available to play cards"""
        return (available_mana >= self._cost)
