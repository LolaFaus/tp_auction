# pylint: disable=missing-docstring
"""Blind auction (enchère au premier prix sous pli cacheté)."""

from auction import Auction


class BlindAuction(Auction):

    def __init__(self, cli=None):
        super().__init__(cli)
        self.name = "Blind"

    def auction_loop(self, opening_bid, bidders):
        offers = self.sealed_round(opening_bid, bidders)
        if not offers:
            return None, opening_bid
        best_bid, winner = offers[0]
        # le gagnant paie SA propre offre
        return winner, best_bid


if __name__ == "__main__":
    auction = BlindAuction()
    auction.play()
