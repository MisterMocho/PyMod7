"""
Main entry point for the DataDeck Tournament Platform demonstration.

This script serves as an integration test for the advanced game features,
specifically focusing on:
1.  **Multiple Inheritance**: Using `TournamentCard` which combines `Card`,
    `Combatable`, and `Rankable`.
2.  **Platform Management**: Using `TournamentPlatform` to manage identities,
    matchmaking, and global statistics.
3.  **Ranking System**: Verifying that ELO ratings update
    correctly after combat.
"""
from .TournamentCard import TournamentCard
from .TournamentPlatform import TournamentPlatform


def main() -> None:
    """
    Orchestrate the Tournament Platform demonstration.

    Execution Flow:
    1.  **Setup**: Initialize the platform and create sample `TournamentCard`
        objects.
    2.  **Registration**: Register cards to the platform, generating unique IDs
        and displaying their base interfaces (Card, Combatable, Rankable).
    3.  **Combat**: simulate a live match between the registered cards to
        trigger win/loss updates and rating recalculations.
    4.  **Reporting**: specific outputs for the Leaderboard (sorted by rating)
        and the final Platform Report (global stats).
    """
    print(
        "\n=== DataDeck Tournament Platform ===\n"
        "\nRegistering Tournament Cards...\n"
    )
    cards = [TournamentCard("Fire Dragon", 5, "Rare", 8, 5, 1200),
             TournamentCard("Ice Wizard", 5, "Uncommon", 6, 5, 1150)]
    tourney = TournamentPlatform()
    card_ids: list[str] = []
    for card in cards:
        info = card.get_card_info()
        card_t_name = tourney.register_card(card)
        card_ids.append(card_t_name)
        bases = [base.__name__ for base in type(card).__bases__]
        print(
            f"{info['name']} (ID: {card_t_name})\n"
            f"- Interfaces: [{', '.join(bases)}]\n"
            f"- Rating: {info['rating']}\n"
            f"- Record: {info['wins']}-{info['losses']}\n"
        )
    print("Creating tournament match...")
    if len(card_ids) >= 2:
        match_result = tourney.create_match(card_ids[0], card_ids[1])
        print(f"Match result: {match_result}\n")
    print("Tournament Leaderboard:")
    leaderboard = tourney.get_leaderboard()
    for i, card in enumerate(leaderboard, 1):
        card_info = card.get_card_info()
        print(f"{i}. {card_info['name']} - Rating: {card_info['rating']} "
              f"({card_info['wins']}-{card_info['losses']})")
    print(
        "\nPlatform Report:\n"
        f"{tourney.generate_tournament_report()}\n"
        "\n=== Tournament Platform Successfully Deployed! ===\n"
        "All abstract patterns working together harmoniously!"
    )


if __name__ == "__main__":
    main()
