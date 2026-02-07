"""Main script for EX1 Deck Builder"""

from ex0 import Card, CreatureCard
from ex1 import Deck, SpellCard, ArtifactCard


def main() -> None:
    """
    It Tests the creation of a deck with all card types and
    simulates the drawing and playing of the cards in the deck.
    """
    print("\n=== DataDeck Deck Builder ===\n"
          "\nBuilding deck with different card types...")
    cards: list[Card] = [
        CreatureCard("Fire Dragon", 5, "Legendary", 7, 5),
        SpellCard("Lightning Bolt", 3, "Rare", "damage"),
        ArtifactCard("Mana Crystal", 2, "Common", 999,
                     "Permanent +1 Mana per turn")
    ]
    deck = Deck()
    for card in cards:
        deck.add_card(card)
    print(f"Deck stats: {deck.get_deck_stats()}\n"
          "\nDrawing and playing cards:\n")
    while True:
        try:
            card_drawn = deck.draw_card()
            card_name = card_drawn.get_card_info()['name']
            card_type = card_drawn.get_card_info()['type']
            print(f"Drew: {card_name} ({card_type})\n"
                  f"Play result: {card_drawn.play({})}\n")
        except IndexError:
            break
    print("Polymorphism in action: Same interface, different card behaviors!")


if __name__ == "__main__":
    main()
