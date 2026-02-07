"""Module that defines the combat interface for special combat attributes"""

from abc import ABC, abstractmethod
from typing import Any


class Combatable(ABC):
    """
    Sets the contract of methods that entities that inherit this class
    must follow.
    """
    @abstractmethod
    def attack(self, target: Any) -> dict[str, Any]:
        """
        Initiate an attack against a specific target.

        Args:
            target (Any): The entity receiving the attack.

        Returns:
            dict[str, Any]: A dictionary containing details of the attack,
            such as damage dealt and the target's status.
        """
        pass

    @abstractmethod
    def defend(self, incoming_damage: int) -> dict[str, Any]:
        """
        Process incoming damage and calculate the defense outcome.

        Args:
            incoming_damage (int): The amount of raw damage received.

        Returns:
            dict[str, Any]: A dictionary containing damage taken,
            mitigated, and the entity's survival status.
        """
        pass

    @abstractmethod
    def get_combat_stats(self) -> dict[str, Any]:
        """
        Retrieve the current combat-related statistics.

        Returns:
            dict[str, Any]: A dictionary containing attributes like
            health, attack power, and defense capabilities.
        """
        pass
