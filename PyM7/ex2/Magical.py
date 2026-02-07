"""Module that defines the magical interface for cards that can use magic"""

from abc import ABC, abstractmethod
from typing import Any


class Magical(ABC):
    """
    Sets the contract of methods that entities that inherit this class
    must follow.
    """
    @abstractmethod
    def cast_spell(self, spell_name: str,
                   targets: list[Any]) -> dict[str, Any]:
        """
        Cast a specific spell on a list of targets.

        Args:
            spell_name (str): The name of the spell to cast.
            targets (list[Any]): A list of targets affected by the spell.

        Returns:
            dict[str, Any]: A dictionary containing spell details and effects.
        """
        pass

    @abstractmethod
    def channel_mana(self, amount: int) -> dict[str, Any]:
        """
        Recover or generate mana for the entity.

        Args:
            amount (int): The amount of mana to channel.

        Returns:
            dict[str, Any]: Dictionary with the channeled amount and new total
        """
        pass

    @abstractmethod
    def get_magic_stats(self) -> dict[str, Any]:
        """
        Retrieve the current magical statistics of the entity.

        Returns:
            dict[str, Any]: A dictionary containing mana pool and other stats.
        """
        pass
