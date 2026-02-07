"""Module that defines the GameStrategy interface"""
from abc import ABC, abstractmethod
from ex0.Card import Card
from typing import Any


class GameStrategy(ABC):
    """
    The abstract base class for a Game Strategy (Strategy Pattern).

    This interface defines the contract that all concrete strategies (e.g.,
    Aggressive, Defensive, Control) must implement. It allows the GameEngine
    to switch between different playstyles dynamically at runtime without
    changing its internal logic.
    """
    @abstractmethod
    def execute_turn(self, hand: list[Card],
                     battlefield: list[Any]) -> dict[str, Any]:
        """
        Execute a single turn based on the strategy's logic.

        The strategy analyzes the hand and the battlefield to decide which
        cards to play and which targets to attack.

        Args:
            hand (list[Card]): The list of cards currently available to play.
            battlefield (list[Any]): The current state of the board
            (enemies/minions).

        Returns:
            dict[str, Any]: A summary of the turn actions, containing:
                - "cards_played": List of card names played.
                - "mana_used": Total mana consumed.
                - "targets_attacked": List of targets that took damage.
                - "damage_dealt": Total damage inflicted.
        """
        pass

    @abstractmethod
    def get_strategy_name(self) -> str:
        """
        Retrieve the unique identifier or name of this strategy.

        Returns:
            str: The name of the strategy class (e.g., 'AggressiveStrategy').
        """
        pass

    @abstractmethod
    def prioritize_targets(self, available_targets: list[Any]) -> list[Any]:
        """
        Determine the order of attack targets.

        Sorts the list of potential targets based on the strategy's goals
        (e.g., Face strategies prioritize the Enemy Player; Control strategies
        prioritize minions).

        Args:
            available_targets (list[Any]):
            A list of valid target objects or strings.

        Returns:
            list[Any]:
            The sorted list of targets, with the highest priority first.
        """
        pass
