"""
Module that combinates the data from factory and strategy to simulate a
playable environment.
"""
from .CardFactory import CardFactory
from .GameStrategy import GameStrategy
from ex0.Card import Card
from typing import Any


class GameEngine:
    """"
    The orchestrator that combines a Factory and a Strategy to run a
    game simulation.

    This engine manages the game state, specifically tracking the number of
    turns, total damage dealt, and total cards generated.
    It uses the Abstract Factory pattern to create cards and the Strategy
    pattern to determine how those cards are played.
    """
    def __init__(self) -> None:
        """
        Initialize a new GameEngine instance with zeroed counters.

        Sets up the internal state for tracking turns, total damage, and card
        counts. The factory and strategy must be configured separately using
        `configure_engine`.
        """
        self._turns = 0
        self._factory: CardFactory | None = None
        self._strategy: GameStrategy | None = None
        self._total_damage = 0
        self._total_cards = 0

    def configure_engine(self, factory: CardFactory,
                         strategy: GameStrategy) -> None:
        """
        Inject the required dependencies into the engine.

        Args:
            factory (CardFactory): The factory instance used to generate cards.
            strategy (GameStrategy): The strategy instance used to play turns.
        """
        self._factory = factory
        self._strategy = strategy

    def simulate_turn(self) -> dict[str, Any]:
        """
        Execute a single simulation turn.

        This method performs the following steps:
        1. Uses the factory to generate a random 2-card deck.
        2. Manually appends a specific 'Dragon' creature to the hand (for demo)
        3. Prints the current hand to the console.
        4. Delegates the play logic to the configured Strategy.
        5. Updates internal statistics (turn count, total damage).

        Returns:
            dict[str, Any]: A dictionary containing the results of the turn
                            (cards played, mana used, damage dealt, etc.).

        Raises:
            ValueError: If the engine has not been configured with a valid
                        Factory or Strategy.
        """
        if isinstance(self._factory, CardFactory):
            deck_data = self._factory.create_themed_deck(2)
            hand: list[Card] = deck_data["cards"]
            hand.append(self._factory.create_creature("Dragon"))
            hand_display: list[str] = []
            for card in hand:
                info = card.get_card_info()
                hand_display.append(f"{info['name']} ({info['cost']})")
            print(f"Hand: [{', '.join(hand_display)}]")
            battlefield: list[Any] = []
            self._total_cards += len(hand)
            if isinstance(self._strategy, GameStrategy):
                turn_result = self._strategy.execute_turn(hand, battlefield)
                self._turns += 1
                self._total_damage += turn_result["damage_dealt"]
                return turn_result
            else:
                raise ValueError("Invalid strategy")
        else:
            raise ValueError("Invalid factory")

    def get_engine_status(self) -> dict[str, Any]:
        """
        Retrieve a summary of the current game session.

        Returns:
            dict[str, Any]: A dictionary containing:
                - "turns_simulated": Number of turns run so far.
                - "strategy_used": The class name of the current strategy.
                - "total_damage": Cumulative damage dealt across all turns.
                - "cards_created": Total number of cards generated.
        """
        return {
            "turns_simulated": self._turns,
            "strategy_used": type(self._strategy).__name__,
            "total_damage": self._total_damage,
            "cards_created": self._total_cards
        }
