# pylint: disable=missing-docstring
"""English auction (enchère ascendante à plusieurs tours)."""

from auction import Auction


class EnglishAuction(Auction):

    def __init__(self, cli=None):
        super().__init__(cli)
        self.name = "English"

    def auction_loop(self, opening_bid, bidders):
        standing_bid = opening_bid
        winner = None
        someone_bid = True
        # boucle extérieure : les tours
        while someone_bid:
            someone_bid = False
            # boucle intérieure : les enchérisseurs, dans l'ordre
            for bidder in bidders:
                bid = self.ask_bid(
                    f"Standing bid is {standing_bid}. {bidder} bids:"
                )
                if bid is not None and bid > standing_bid:
                    standing_bid = bid
                    winner = bidder
                    someone_bid = True
        # on s'arrête après un tour complet où tout le monde a passé
        return winner, standing_bid


if __name__ == "__main__":
    auction = EnglishAuction()
    auction.play()
