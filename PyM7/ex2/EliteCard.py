"""
This module implements the class EliteCard that inherits from 3 different
base classes
"""
from ex0.Card import Card
from .Combatable import Combatable
from .Magical import Magical
from typing import Any


class EliteCard(Card, Combatable, Magical):
    """
    A versatile card that implements Card fundamentals,
    Combat mechanics, and Magic systems simultaneously.
    """
    def __init__(self, name: str, cost: int, rarity: str, attack: int,
                 armored_hp: int, mana: int, combat_type: str):
        """
        Initialize an EliteCard with combat and magic stats.

        Args:
            name (str): The name of the card.
            cost (int): The mana cost to play the card.
            rarity (str): The rarity level.
            attack (int): The offensive power.
            armored_hp (int): Health that also acts as damage reduction.
            mana (int): The internal mana pool for casting spells.
            combat_type (str): The style of combat (e.g., 'Melee').
        """
        super().__init__(name, cost, rarity)
        self._attack = attack
        self._health = armored_hp
        self._mana_pool = mana
        self._combat_type = combat_type

    def play(self, game_state: dict[str, Any]) -> dict[str, Any]:
        """
        Plays the elite card to the board.

        Args:
            game_state (dict[str, Any]): The current state of the game.

        Returns:
            dict[str, Any]: The play result including card name and status.
        """
        return super().play(game_state)

    def get_card_info(self) -> dict[str, Any]:
        """
        Aggregates all stats from Card, Combatable, and Magical interfaces.

        Returns:
            dict[str, Any]: A combined dictionary of all card attributes.
        """
        return (super().get_card_info() | self.get_combat_stats() |
                self.get_magic_stats())

    def attack(self, target: Any) -> dict[str, Any]:
        """
        Performs an attack on a target.

        Calculates damage based on the target's health (if they can defend)
        to simulate armor penetration or raw damage.

        Args:
            target (Any): The entity being attacked.

        Returns:
            dict[str, Any]: A summary of the attack, including damage dealt.
        """
        damage_dealt: int = (max(0, self._attack -
                             target.get_card_info()['health'])
                             if hasattr(target, "defend") else self._attack)
        return {"attacker": self._name,
                "target": target.get_card_info()['name'],
                "damage": damage_dealt, 'combat_type': self._combat_type}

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
        return {"health": self._health, "attack": self._attack,
                "mana_pool": self._mana_pool, "combat_type": self._combat_type}

    def cast_spell(self, spell_name: str,
                   targets: list[Any]) -> dict[str, Any]:
        """
        Casts a spell on multiple targets, consuming mana.

        Args:
            spell_name (str): The name of the spell to cast.
            targets (list[Any]): A list of targets affected by the spell.

        Returns:
            dict[str, Any]: The spell result, including total mana consumed.
        """
        target_list: list[str] = []
        mana_used: int = 0
        for i, target in enumerate(targets, 1):
            name: str = target.get_card_info()['name'] + str(i)
            target_list.append(name)
            self._mana_pool -= 2
            mana_used += 2
        return {"caster": self._name, "spell": spell_name,
                "targets": target_list, "mana_used": mana_used}

    def channel_mana(self, amount: int) -> dict[str, Any]:
        """
        Regenerates mana for the card.

        Args:
            amount (int): The amount of mana to restore.

        Returns:
            dict[str, Any]: The amount channeled and the new total mana.
        """
        self._mana_pool += amount
        return {
            "channeled": amount,
            "total_mana": self._mana_pool
        }

    def get_magic_stats(self) -> dict[str, Any]:
        """
        Retrieves the magic-related attributes.

        Returns:
            dict[str, Any]: The current mana pool.
        """
        return {"mana_pool": self._mana_pool}
