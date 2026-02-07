"""
Fantasy Themed factory that supports creation of all mandatory types set by
CardFactory blueprint.
"""
from .CardFactory import CardFactory
from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard
from ex2.EliteCard import EliteCard
from typing import Any
import random


class FantasyCardFactory(CardFactory):
    """
    Concrete factory that creates Fantasy-themed cards.

    This class implements the CardFactory interface to produce specific
    fantasy units (Dragons, Goblins), elemental spells, and magical artifacts.
    It maintains an internal 'database' of card definitions and handles
    random generation when specific cards are not requested.
    """

    def __init__(self) -> None:
        """
        Initialize the factory with a persistent database of card definitions.

        Sets up dictionaries for creatures, spells, artifacts, and elite units,
        defining their stats (cost, attack, health, rarity, etc.).
        """
        self._creatures: dict[str, Any] = {
            "Dragon": {"name": "Fire Dragon", "cost": 5, "rarity": "Legendary",
                       "attack": 7, "health": 5},
            "Goblin": {"name": "Goblin Warrior", "cost": 2, "rarity": "Common",
                       "attack": 2, "health": 2},
            "Elf": {"name": "Elven Archer", "cost": 3, "rarity": "Rare",
                    "attack": 3, "health": 3},
            "Troll": {"name": "Cave Troll", "cost": 4, "rarity": "Rare",
                      "attack": 4, "health": 6},
        }
        self._spells: dict[str, Any] = {
            "Fireball": {"name": "Fireball", "cost": 3,
                         "rarity": "Rare", "effect_type": "damage"},
            "Ice": {"name": "Ice Freeze", "cost": 2,
                    "rarity": "Common", "effect_type": "debuff"},
            "Lightning": {"name": "Lightning Bolt", "cost": 3,
                          "rarity": "Rare", "effect_type": "damage"},
            "Heal": {"name": "Lesser Heal", "cost": 2,
                     "rarity": "Common", "effect_type": "heal"},
        }
        self._artifacts: dict[str, Any] = {
            "Mana Ring": {"name": "Mana Ring", "cost": 2, "rarity": "Rare",
                          "durability": 3, "effect": "Add +1 Mana"},
            "Sword": {"name": "Vorpal Sword", "cost": 4, "rarity": "Epic",
                      "durability": 5, "effect": "Double Damage"},
        }
        self._elite: dict[str, Any] = {
            "Arcane": {"name": "Arcane Warrior", "cost": 5, "rarity": "Epic",
                       "attack": 8, "health": 3, "mana_pool": 8,
                       "combat_type": "melee"}
        }

    def _get_card_data(self, name_or_power: str | int | None,
                       database: dict[
                           str, dict[str, str | int]]) -> dict[str, str | int]:
        """
        Helper method to retrieve card data from a specific category database.

        Args:
            name_or_power (str | int | None):
                - If str: Looks up by dictionary key (ID) or internal 'name'.
                - If int: Looks for a card with specific mana cost (randomly
                  selects one if multiple exist).
                - If None: Returns a random card from the database.
            database (dict[str, Any]): The specific dictionary to search
                                       (e.g., self._creatures).

        Returns:
            dict[str, Any]: The dictionary containing the card's statistics.
        """
        if isinstance(name_or_power, str):
            if name_or_power in database:
                return database[name_or_power]
            for data in database.values():
                if data["name"] == name_or_power:
                    return data
            key = random.choice(list(database.keys()))
            return database[key]
        elif isinstance(name_or_power, int):
            candidates = [data for data in database.values()
                          if data["cost"] == name_or_power]
            if candidates:
                return random.choice(candidates)
            key = random.choice(list(database.keys()))
            return database[key]
        key = random.choice(list(database.keys()))
        return database[key]

    def create_creature(self, name_or_power: str |
                        int | None = None) -> CreatureCard:
        """
        Create a new Fantasy Creature card.

        Args:
            name_or_power (str | int | None): Name or mana cost target.

        Returns:
            CreatureCard: An instance of a creature (e.g., Dragon, Goblin).
        """
        data = self._get_card_data(name_or_power, self._creatures)
        return CreatureCard(
            str(data["name"]),
            int(data["cost"]),
            str(data["rarity"]),
            int(data["attack"]),
            int(data["health"])
        )

    def create_spell(self, name_or_power: str |
                     int | None = None) -> SpellCard:
        """
        Create a new Elemental Spell card.

        Args:
            name_or_power (str | int | None): Name or mana cost target.

        Returns:
            SpellCard: An instance of a spell (e.g., Fireball, Heal).
        """
        data = self._get_card_data(name_or_power, self._spells)
        return SpellCard(
            str(data["name"]),
            int(data["cost"]),
            str(data["rarity"]),
            str(data["effect_type"])
        )

    def create_artifact(self, name_or_power: str |
                        int | None = None) -> ArtifactCard:
        """
        Create a new Magical Artifact card.

        Args:
            name_or_power (str | int | None): Name or mana cost target.

        Returns:
            ArtifactCard: An instance of an artifact (e.g., Mana Ring).
        """
        data = self._get_card_data(name_or_power, self._artifacts)
        return ArtifactCard(
            str(data["name"]),
            int(data["cost"]),
            str(data["rarity"]),
            int(data["durability"]),
            str(data["effect"])
        )

    def create_elite(self, name_or_power: str |
                     int | None = None) -> EliteCard:
        """
        Create a new Elite Unit card.

        Args:
            name_or_power (str | int | None): Name or mana cost target.

        Returns:
            EliteCard: An instance of an elite unit.
        """
        data = self._get_card_data(name_or_power, self._elite)
        return EliteCard(
            str(data["name"]),
            int(data["cost"]),
            str(data["rarity"]),
            int(data["attack"]),
            int(data["health"]),
            int(data["mana_pool"]),
            str(data["combat_type"])
        )

    def create_themed_deck(self, size: int) -> dict[str, Any]:
        """
        Creates a balanced deck containing Creatures, Spells, Artifacts,
        and Elite cards using a weighted probability distribution.

        Distribution:
            - 40% Creatures
            - 30% Spells
            - 20% Artifacts
            - 10% Elite Cards

        Args:
            size (int): The number of cards to generate.

        Returns:
            dict[str, Any]: A dictionary with 'deck_name'
            and the list of 'cards'.
        """
        deck: list[Card] = []
        for _ in range(size):
            roll = random.random()

            if roll < 0.4:
                deck.append(self.create_creature())
            elif roll < 0.7:
                deck.append(self.create_spell())
            elif roll < 0.9:
                deck.append(self.create_artifact())
            else:
                deck.append(self.create_elite())

        return {"deck_name": "Fantasy Legion", "cards": deck}

    def get_supported_types(self) -> dict[str, Any]:
        """
        Retrieve all available card types this factory can produce.

        Returns:
            dict[str, Any]: A dictionary listing the names of all supported
                            creatures, spells, artifacts, and elite units.
        """
        return {
            "creatures": [d["name"] for d in self._creatures.values()],
            "spells": [d["name"] for d in self._spells.values()],
            "artifacts": [d["name"] for d in self._artifacts.values()],
            "elite": [d["name"] for d in self._elite.values()]
        }
