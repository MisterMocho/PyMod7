"""
Main entry point for the DataDeck Game Engine demonstration.

This script serves as the 'Client' in the design pattern architecture.
It demonstrates the integration of the **Abstract Factory Pattern**
(for creating card assets) and the **Strategy Pattern**
(for defining AI behavior).

It sets up the GameEngine, injects the dependencies (FantasyCardFactory and
AggressiveStrategy), and runs a simulation to verify the system's flexibility.
"""
from .GameEngine import GameEngine
from .FantasyCardFactory import FantasyCardFactory
from .AggressiveStrategy import AggressiveStrategy
import sys


def main() -> None:
    """
    Orchestrate the Game Engine demonstration.

    Execution Flow:
    1.  **Setup**: Initializes the GameEngine, FantasyCardFactory, and
        AggressiveStrategy.
    2.  **Configuration**: Injects the factory and strategy into the engine.
    3.  **Inspection**: Prints the types of cards the factory can produce.
    4.  **Simulation**: Runs `simulate_turn()` to generate a hand and play it.
    5.  **Reporting**: Displays the turn results and the final engine status.
    """
    print(
        "\n=== DataDeck Game Engine ===\n"
        "\nConfiguring Fantasy Card Game..."
    )
    factory = FantasyCardFactory()
    strategy = AggressiveStrategy()
    engine = GameEngine()
    engine.configure_engine(factory, strategy)
    available_types = factory.get_supported_types()
    print(
        f"Factory: {type(factory).__name__}\n"
        f"Strategy: {strategy.get_strategy_name()}\n"
        f"Available types: {available_types}\n"
        "\nSimulating agressive turn..."
    )
    try:
        turn_result = engine.simulate_turn()
    except ValueError as e:
        print(f"Error: {e}")
        sys.exit()
    print(
        "\nTurn execution:\n"
        f"Strategy: {strategy.get_strategy_name()}\n"
        f"Actions: {turn_result}\n"
        "\nGame Report:\n"
        f"{engine.get_engine_status()}\n"
        "\nAbstract Factory + Strategy Pattern: Maximum flexibility achieved!"
    )


if __name__ == "__main__":
    main()
