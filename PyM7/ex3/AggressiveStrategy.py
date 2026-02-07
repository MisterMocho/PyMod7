"""Module that focus on an automatic agressive strategy"""
from .GameStrategy import GameStrategy
from ex0.Card import Card
from ex0.CreatureCard import CreatureCard
from ex1.SpellCard import SpellCard
from ex2.EliteCard import EliteCard
from typing import Any


class AggressiveStrategy(GameStrategy):
    """
    A concrete strategy implementation that focuses on dealing maximum damage
    directly to the opponent (Face Aggro).

    This strategy prioritizes the 'Enemy Player' as the primary target and
    attempts to play as many low-cost cards as possible to maximize
    damage output.
    """
    def get_strategy_name(self) -> str:
        """
        Retrieve the name of the strategy.

        Returns:
            str: The name of the class (e.g., 'AggressiveStrategy').
        """
        return self.__class__.__name__

    def prioritize_targets(self, available_targets: list[Any]) -> list[Any]:
        """
        Sort potential targets to prioritize the Enemy Player.

        Args:
            available_targets (list[Any]): A list of valid target objects
            or strings.

        Returns:
            list[Any]: The sorted list where 'Enemy Player' is always index 0.
        """
        return sorted(available_targets, key=lambda t: t != "Enemy Player")

    def execute_turn(self, hand: list[Card],
                     battlefield: list[Any]) -> dict[str, Any]:
        """
        Execute a single turn using the aggressive logic.

        The strategy sorts the hand by cost (ascending) to play as many cards
        as possible. It calculates damage based on the card type (Creature,
        Elite, or Spell) and tracks the mana usage.

        Args:
            hand (list[Card]): The list of cards currently available to play.
            battlefield (list[Any]): The current state of the board
            (enemies/minions).

        Returns:
            dict[str, Any]: A summary of the turn actions, containing:
                - "cards_played": List of names of cards successfully played.
                - "mana_used": Total mana consumed.
                - "targets_attacked": List of targets that took damage.
                - "damage_dealt": Total damage inflicted this turn.
        """
        mana_pool: int = 10
        cards_played: list[str] = []
        damage_dealt: int = 0
        mana_used: int = 0
        all_potential_targets = ["Enemy Player"] + battlefield
        prioritized_targets = self.prioritize_targets(all_potential_targets)
        primary_target = prioritized_targets[0]
        targets_attacked: list[str] = []
        target_is_card = hasattr(primary_target, "play")
        hand.sort(key=lambda c: c.get_card_info()['cost'])

        for card in hand:
            if card.is_playable(mana_pool):
                card.play({})
                info = card.get_card_info()
                mana_used += info['cost']
                mana_pool -= info['cost']
                cards_played.append(info['name'])
                damage_this_turn = damage_dealt
                if isinstance(card, CreatureCard):
                    if target_is_card:
                        attack_info: dict[str, Any] = (card.attack_target
                                                       (primary_target))
                        damage_dealt += attack_info['damage_dealt']
                    else:
                        damage_dealt += info['attack']
                elif isinstance(card, EliteCard):
                    if target_is_card:
                        attack_info: dict[str, Any] = (card.attack
                                                       (primary_target))
                        damage_dealt += attack_info["damage"]
                    else:
                        damage_dealt += info['attack']

                elif (isinstance(card, SpellCard) and
                      info['effect_type'] == 'damage'):
                    if target_is_card:
                        damage_dealt += (max(0, info['cost'] - primary_target
                                         .get_card_info()['health'])
                                         if hasattr(primary_target, "defend")
                                         else info['cost'])
                    else:
                        damage_dealt += info['cost']
                if damage_dealt > damage_this_turn:
                    target_name = (primary_target.get_card_info()['name']
                                   if target_is_card else primary_target)
                    if target_name not in targets_attacked:
                        targets_attacked.append(target_name)
                else:
                    continue
        return {
            "cards_played": cards_played, "mana_used": mana_used,
            "targets_attacked": targets_attacked, "damage_dealt": damage_dealt
        }
