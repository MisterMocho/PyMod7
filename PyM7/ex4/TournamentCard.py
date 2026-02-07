"""
Module that inherits from three classes making cards that fight and
support their own ranking system
"""
from ex0.Card import Card
from ex2.Combatable import Combatable
from .Rankable import Rankable
from typing import Any


class TournamentCard(Card, Combatable, Rankable):
    """
    A specialized Card that can engage in combat and track its own ranking.

    This class utilizes multiple inheritance to combine:
    - Card: Basic identity (name, cost, rarity).
    - Combatable: Ability to attack and defend.
    - Rankable: Ability to track wins, losses, and ELO/Rating.
    """
    def __init__(self, name: str, cost: int, rarity: str, attack: int,
                 armored_hp: int, rating: int):
        """
        Initialize a new TournamentCard.

        Args:
            name (str): The name of the card.
            cost (int): The mana cost.
            rarity (str): The rarity classification.
            attack (int): The offensive power.
            health (int): The hit points (also acts as damage threshold).
            rating (int): The starting tournament ELO/Score.
        """
        super().__init__(name, cost, rarity)
        self._attack = attack
        self._health = armored_hp
        self._rating = rating
        self._wins = 0
        self._defeats = 0

    def play(self, game_state: dict[str, Any]) -> dict[str, Any]:
        """
        Play the card, triggering its base effect.
        Args:
            game_state (dict[str, Any]): The current state of the game.
        Returns:
            dict[str, Any]: The effect of playing the card.
        """
        return super().play(game_state)

    def attack(self, target: Any) -> dict[str, Any]:
        """
        Performs an attack on a target.
        Calculates damage based on the target's health (if they can defend)
        to simulate armor penetration or raw damage.
        Args:
            target (Any): The entity being attacked.
        Returns:
            dict[str, Any]: A summary of the attack, raw attack power
            and expected damage dealt to defender after calculations.
        """
        damage_dealt: int = (max(0, self._attack -
                             target.get_card_info()['health'])
                             if hasattr(target, "defend") else self._attack)
        return {"attacker": self._name,
                "target": target.get_card_info()['name'],
                "attack_power": self._attack,
                "damage": damage_dealt}

    def defend(self, incoming_damage: int) -> dict[str, Any]:
        """
        Mitigates incoming damage using current health as armor.

        The health value reduces the incoming damage, and any remaining
        damage reduces the health.

        Args:
            incoming_damage (int): The raw damage received.

        Returns:
            dict[str, Any]: The defense result, including damage taken
            and blocked.
        """
        damage_taken: int = max(0, incoming_damage - self._health)
        dmg_blocked: int = (incoming_damage - damage_taken)
        self._health -= damage_taken
        return {"defender": self._name, "damage_taken": damage_taken,
                "damage_blocked": dmg_blocked, "still_alive": self._health > 0}

    def get_combat_stats(self) -> dict[str, Any]:
        """
        Retrieves the specific combat-related attributes.

        Returns:
            dict[str, Any]: Health, attack, mana pool, and combat type.
        """
        return {"health": self._health, "attack": self._attack}

    def get_card_info(self) -> dict[str, Any]:
        """
        Aggregates all stats from Card, Combatable, and Magical interfaces.

        Returns:
            dict[str, Any]: A combined dictionary of all card attributes.
        """
        return (super().get_card_info() | self.get_combat_stats() |
                self.get_rank_info())

    def update_wins(self, wins: int) -> None:
        """
        Increment the win counter.
        Args:
            wins (int): Number of wins to add.
        """
        self._wins += wins

    def update_losses(self, losses: int) -> None:
        """
        Increment the loss counter.
        Args:
            losses (int): Number of losses to add.
        """
        self._defeats += losses

    def calculate_rating(self) -> int:
        """
        Recalculate the card's rating based on its win/loss record.
        Formula: Current Rating + (Wins * 16) - (Losses * 16).
        The rating cannot drop below 0.
        Returns:
            int: The new rating.
        """
        self._rating += (self._wins * 16) - (self._defeats * 16)
        if self._rating < 0:
            self._rating = 0
        return self._rating

    def get_rank_info(self) -> dict[str, Any]:
        """
        Retrieve the ranking statistics.
        Returns:
            dict[str, Any]: Dictionary containing 'rating', 'wins'
            and 'losses'.
        """
        return {"rating": self._rating, "wins": self._wins,
                "losses": self._defeats}
