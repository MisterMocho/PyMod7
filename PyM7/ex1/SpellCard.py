"""This module implements the SpellCard class"""

from ex0.Card import Card
from typing import Any


class SpellCard(Card):
    """
    Implementation of Card representing a single-use spell.
    """
    def __init__(self, name: str, cost: int, rarity: str, effect_type: str):
        """
        Initializing a new SpellCard attributes.

        Args:
            name (str): The name of the spell.
            cost (int): The mana cost to cast the spell.
            rarity (str): The rarity level of the card.
            effect_type (str): The category of effect (e.g., 'damage', 'heal').
        """
        super().__init__(name, cost, rarity)
        self._effect_type = effect_type

    def play(self, game_state: dict[str, Any]) -> dict[str, Any]:
        """
        Execute the action of playing the spell card required by ABM.

        Args:
            game_state (dict[str, Any]): The current state of the game.

        Returns:
            dict[str, Any]: A result dictionary describing the spell's effect.
        """
        match self._effect_type:
            case "damage":
                effect = f"Deal {self._cost} damage to target"
            case "heal":
                effect = f"Heal target by {self._cost}"
            case "buff":
                effect = "Buff target"
            case "debuff":
                effect = "Debuff target"
            case _:
                raise ValueError("Unknown spell effect")
        return super().play(game_state) | {
            "effect": effect
        }

    def resolve_effect(self, targets: list[Any]) -> dict[str, Any]:
        """
        Appllies the spell's effect to a list of targets (list[Any]):

        Returns -> dict[str, Any]:
        A dictionary reporting the type of effect applied
        and the names of the targets.
        """
        target_names: list[str] = []
        for target in targets:
            target_names.append(target.get_card_info()['name'])
        return {
            "effect_applied": self._effect_type,
            "applied_to": ", ".join(target_names)
        }

    def get_card_info(self) -> dict[str, Any]:
        """Returns info on the shared attributes plus its own effect"""
        return super().get_card_info() | {"effect_type": self._effect_type}
