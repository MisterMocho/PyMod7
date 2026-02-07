"""Main script for ex2 Ability System"""
from .EliteCard import EliteCard
import inspect


def main() -> None:
    """
    It tests the creation of EliteCards, a card belonging to a class that
    inherits the methods of 3 ABC and unique interactions they have because
    of the unique interfaces.
    """
    print("\n=== DataDeck Ability System ===\n")
    arcane_warrior = EliteCard("Arcane Warrior", 5, "Epic", 8, 3, 8, "melee")
    enemy = EliteCard("Enemy", 4, "Epic", 5, 3, 1, "melee")
    enemy1 = EliteCard("Enemy", 4, "Epic", 5, 3, 1, "melee")
    enemy2 = EliteCard("Enemy", 4, "Epic", 5, 3, 1, "melee")
    print(f"{type(arcane_warrior).__name__} capabilities:")
    for base in EliteCard.__bases__:
        if base.__name__ == "object":
            continue
        methods = [
            name for name, func in base.__dict__.items()
            if inspect.isfunction(func) and not name.startswith("_")
        ]
        print(f"- {base.__name__}: {methods}")
    print(
        f"\nPlaying {arcane_warrior.get_card_info()['name']} "
        f"({arcane_warrior.get_card_info()['type']} Card):\n"
        "\nCombat phase:\n"
        f"Attack result: {arcane_warrior.attack(enemy)}\n"
        "Defense result: "
        f"{arcane_warrior.defend(enemy.get_card_info()['attack'])}\n"
        "\nMagic phase:\n"
        "Spell cast: "
        f"{arcane_warrior.cast_spell('Fireball', [enemy1, enemy2])}\n"
        "Mana channel: "
        f"{arcane_warrior.channel_mana(3)}\n"
        "\nMultiple interface implementation successful!"
    )


if __name__ == "__main__":
    main()
