from itertools import count

# CLI = Command Line Interface
from utils import Cli


class Auction():
    name = "Generic"

    def __init__(self, cli=None):
        self.cli = cli if cli else Cli()

    def play(self):
        self.cli.display(f"Started auction of type: {self.name}")
        opening_bid = self.ask_opening_bid()
        bidders = self.ask_bidders()
        winner, price = self.auction_loop(opening_bid, bidders)
        self.announce_winner(winner, price)

    def auction_loop(self, opening_bid, bidders):
        """
        Fait se dérouler les enchères.
        Doit retourner un tuple (winner, price), avec winner = None
        si personne n'a enchéri.
        """
        raise NotImplementedError("Subclasses must implement this method")

    def ask_opening_bid(self):
        opening_bid = int(
            self.cli.prompt('Please enter the amount for the opening bid:')
        )
        self.cli.display(f"Opening bid is: {opening_bid}")
        return opening_bid

    def ask_bidders(self):
        bidders = []
        for index in count(1):
            bidder = self.cli.prompt(
                f"Enter name for bidder {index} (enter nothing to move on):"
            )
            if not bidder:         
                break
            bidders.append(bidder)
        self.cli.display(f"\nBidders are: {', '.join(bidders)}\n")
        return bidders

    def announce_winner(self, winner, price):
        self.cli.display("\n~~~~~~~~\n")
        if winner is None:
            self.cli.display("No winner for this auction.")
        else:
            self.cli.display(f"Winner is {winner}. Winning bid is {price}.")

  
    def ask_bid(self, message):
        """Demande une enchère; retourne un int, ou None si le joueur passe."""
        bid = self.cli.prompt(message)
        return int(bid) if bid else None

    def sealed_round(self, opening_bid, bidders):
        """
        Un tour à plis cachetés : chacun enchérit une fois, sans voir les
        autres. Retourne la liste des offres (montant, nom), triée par
        montant décroissant. Partagé par Blind et Vickrey.
        """
        offers = []
        for bidder in bidders:
            bid = self.ask_bid(f"Opening bid is {opening_bid}. {bidder} bids:")
            if bid is not None and bid > opening_bid:
                offers.append((bid, bidder))
        # à montant égal, le premier à avoir enchéri reste devant
        offers.sort(key=lambda offer: offer[0], reverse=True)
        return offers
