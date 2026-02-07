"""
Module that sets the blueprint for ranking calculating interfaces
"""
from abc import ABC, abstractmethod
from typing import Any


class Rankable(ABC):
    """
    The abstract interface for any entity that competes in a ranked system.

    This interface defines the essential methods required for tracking
    competitive performance, including calculating ratings,
    updating win/loss records, and retrieving ranking statistics.

    Classes implementing this interface (like TournamentCard)
    must provide concrete logic for how these stats change.
    """
    @abstractmethod
    def calculate_rating(self) -> int:
        """
        Calculate the current rating score of the entity.

        This method should implement a specific algorithm (e.g., ELO-like,
        win-rate based) to determine a numerical value representing the
        entity's skill level.

        Returns:
            int: The calculated rating.
        """
        pass

    @abstractmethod
    def update_wins(self, wins: int) -> None:
        """
        Update the entity's win count.
        Args:
            wins (int): The number of wins to add to the current record.
        """
        pass

    @abstractmethod
    def update_losses(self, losses: int) -> None:
        """
        Update the entity's loss count.
        Args:
            losses (int): The number of losses to add to the current record.
        """
        pass

    @abstractmethod
    def get_rank_info(self) -> dict[str, Any]:
        """
        Retrieve a summary of the entity's ranking statistics.
        Returns:
            dict[str, Any]: A dictionary containing relevant ranking data,
                            typically including 'wins', 'losses', and 'rating'.
        """
        pass
