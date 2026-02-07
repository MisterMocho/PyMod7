"""
Module that registers cards in the tournament, battles them
and updates ratings based on wins and losses.
"""
from .TournamentCard import TournamentCard
from typing import Any


class TournamentPlatform:
    """
    Manages the tournament lifecycle, including registering cards,
    running matches, and generating statistics.
    """
    def __init__(self):
        """
        Initialize the platform with empty registries and counters.
        """
        self._cards_registered: dict[str, TournamentCard] = {}
        self._matches_played: int = 0
        self._name_id: dict[str, int] = {}

    def register_card(self, card: TournamentCard) -> str:
        """
        Registers a card into the tournament.
        Generates a unique ID based on the card's name (e.g., "Dragon_001").
        Args:
            card (TournamentCard): The card object to register.
        Returns:
            str: The unique ID assigned to the registered card.
        """
        card_name = card.get_card_info()['name']
        short_name = card_name.rsplit(" ", 1)[-1].lower()
        card_id = None
        if short_name not in self._name_id:
            self._name_id[short_name] = 1
        card_id = f"{short_name}_{self._name_id[short_name]:03d}"
        self._name_id[short_name] += 1
        self._cards_registered[card_id] = card
        return card_id

    def create_match(self, card1_id: str, card2_id: str) -> dict[str, Any]:
        """
        Simulates a deathmatch between two cards.

        The combat loops until one card's health drops to 0 or below.
        Turns swap automatically between attacker and defender.
        Args:
            card1_id (str): The unique ID of the first combatant.
            card2_id (str): The unique ID of the second combatant.
        Returns:
            dict[str, Any]: A dictionary containing the winner ID, loser ID,
                            and their new ratings.
        Raises:
            ValueError: If either ID is not found in the registry.
        """
        card1 = self._cards_registered.get(card1_id)
        card2 = self._cards_registered.get(card2_id)
        if not card1 or not card2:
            raise ValueError("Couldn't find card id")
        attacker, defender = card1, card2
        attacker_id, defender_id = card1_id, card2_id
        while True:
            attack: dict[str, Any] = attacker.attack(defender)
            defender.defend(attack['attack_power'])
            if defender.get_combat_stats()["health"] <= 0:
                attacker.update_wins(1)
                defender.update_losses(1)
                self._matches_played += 1
                break
            attacker, defender = defender, attacker
            attacker_id, defender_id = defender_id, attacker_id
        return {"winner": attacker_id, "loser": defender_id,
                "winner_rating": attacker.calculate_rating(),
                "loser_rating": defender.calculate_rating()}

    def get_leaderboard(self) -> list[TournamentCard]:
        """
        Retrieves all registered cards sorted by their rating (Descending).
        Returns:
            list[TournamentCard]: A list of card objects sorted by rank.
        """
        leaderboard = [card for _, card in self._cards_registered.items()]
        return sorted(leaderboard,
                      key=lambda card: card.get_rank_info()['rating'],
                      reverse=True)

    def generate_tournament_report(self) -> dict[str, Any]:
        """
        Generates a summary report of the tournament status.
        Returns:
            dict[str, Any]: Contains total cards, matches played,
            average rating, and platform status.
        """
        total_cards = len(self._cards_registered)
        card_list = self.get_leaderboard()
        avg = int(sum(card.get_rank_info()["rating"] for card in card_list)
                  / len(card_list) if card_list else 0)
        return {"total_cards": total_cards,
                "matches_played": self._matches_played, 'avg_rating': avg,
                "platform_status": "active"}
