"""Main script for EX0 Card Foundation"""

from ex0.CreatureCard import CreatureCard
from typing import Any
import sys


def main() -> None:
    """
    It Tests the creation of two different Creature cards and tests card
    functionality.
    """
    print(
        "\n=== DataDeck Card Foundation ===\n"
        "\nTesting Abstract Base Class Design:\n"
    )
    try:
        fire_dragon = CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)
        goblin_warrior = CreatureCard("Goblin Warrior", 2, "Common", 2, 2)
    except ValueError as e:
        print(f"{e}")
        sys.exit(1)
    cards_info: dict[str, dict[str, Any]] = {
        "fire_dragon": fire_dragon.get_card_info(),
        "goblin_warrior": goblin_warrior.get_card_info()
    }
    mana: int = 6
    low_mana: int = 3
    print(
        f"{type(fire_dragon).__name__} Info:\n"
        f"{cards_info['fire_dragon']}\n"
        f"\nPlaying {cards_info['fire_dragon']['name']} with "
        f"{mana} mana available:\n"
        f"Playable: {fire_dragon.is_playable(mana)}\n"
        f"Play result: {fire_dragon.play({})}\n"
        f"\n{cards_info['fire_dragon']['name']} attacks "
        f"{cards_info['goblin_warrior']['name']}:\n"
        f"Attack result: {fire_dragon.attack_target(goblin_warrior)}\n"
        f"\nTesting insufficient mana ({low_mana} available):\n"
        f"Playable: {fire_dragon.is_playable(low_mana)}\n"
        "\nAbstract pattern successfully demonstrated!"
    )


if __name__ == "__main__":
    main()
