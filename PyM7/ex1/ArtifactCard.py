"""This module implements ArtifactCard class"""

from ex0.Card import Card
from typing import Any


class ArtifactCard(Card):
    """
    A concrete implementation of Card representing an artifact with
    permanent or limited uses.

    Artifacts remain in play and can be activated multiple times until their
    durability is depleted.
    """
    def __init__(self, name: str, cost: int, rarity: str,
                 durability: int, effect: str):
        """
        Initialize a new ArtifactCard instance.

        Args:
            name (str): The name of the artifact.
            cost (int): The mana cost to play the artifact.
            rarity (str): The rarity level of the card.
            durability (int): The number of times the artifact can be used.
            effect (str): A description of the artifact's effect.

        Raises:
            ValueError: If durability is not positive.
        """
        super().__init__(name, cost, rarity)
        self._durability = durability
        self._effect = effect
        if self._durability <= 0:
            raise ValueError("Artifact must have a positive durability")

    def play(self, game_state: dict[str, Any]) -> dict[str, Any]:
        """
        Execute the action of playing the artifact to the board.

        Args:
            game_state (dict[str, Any]): The current state of the game.

        Returns:
            dict[str, Any]: A result dictionary including the artifact's effect
            description.
        """
        return super().play(game_state) | {"effect": self._effect}

    def activate_ability(self) -> dict[str, Any]:
        """
        Trigger the artifact's ability, consuming one point of durability.

        If the artifact has no durability remaining, the effect will fail.

        Returns:
            dict[str, Any]: A dictionary containing the remaining durability
            and the effect, or a "Broken" message if durability is 0.
        """
        if self._durability <= 0:
            return {"durability": 0, "effect": "Artifact is Broken"}
        self._durability -= 1
        return {"durability": self._durability, "effect": self._effect}

    def get_card_info(self) -> dict[str, Any]:
        """Retrieve the artifact's statistics and state."""
        return super().get_card_info() | {"durability": self._durability,
                                          "effect": self._effect}
