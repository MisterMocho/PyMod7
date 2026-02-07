"""This module defines what a CreatureCard class must be"""

from .Card import Card
from typing import Any


class CreatureCard(Card):
    """
    Defines what methods cards of this type must follow, including an
    attacking mechanic as well as attribute validation.
    """
    def __init__(self, name: str, cost: int, rarity: str,
                 attack: int, health: int):
        """It follows the card blueprint and initializes 2 more variables"""
        super().__init__(name, cost, rarity)
        self._attack = attack
        self._health = health
        if attack <= 0 or health <= 0:
            raise ValueError("Invalid CreatureCard attributes")

    def play(self, game_state: dict[str, Any]) -> dict[str, Any]:
        """Follows ABM and adds effect from playing the creature card"""
        return super().play(game_state) | {
            "effect": "Creature summoned to the battlefield"}

    def attack_target(self, target: Any) -> dict[str, Any]:
        """Function that allows cards to attack a target"""
        damage_dealt: int = (max(0, self._attack -
                             target.get_card_info()['health'])
                             if hasattr(target, "defend") else self._attack)
        return {"attacker": self._name, "target": target._name,
                "damage_dealt": damage_dealt, "combat_resolved": True}

    def get_card_info(self) -> dict[str, Any]:
        """Method that gets card info and adds specific creature info"""
        return super().get_card_info() | {
            "attack": self._attack, "health": self._health}
