# pylint: disable=missing-docstring
"""Vickrey auction (pli cacheté, un tour, au second prix)."""

from auction import Auction


class VickreyAuction(Auction):

    def __init__(self, cli=None):
        super().__init__(cli)
        self.name = "Vickrey"

    def auction_loop(self, opening_bid, bidders):
        offers = self.sealed_round(opening_bid, bidders)
        if not offers:
            return None, opening_bid
        _, winner = offers[0]
        # le gagnant paie la DEUXIÈME meilleure offre,
        # ou le prix de départ s'il est le seul à avoir enchéri
        price = offers[1][0] if len(offers) >= 2 else opening_bid
        return winner, price


if __name__ == "__main__":
    auction = VickreyAuction()
    auction.play()
