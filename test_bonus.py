
import unittest

from english import EnglishAuction
from vickrey import VickreyAuction
from blind import BlindAuction
from auction import Auction
from testing_utils import make_auction


class TestBonus(unittest.TestCase):

    def test_english_nobody_bids(self):
        cli = make_auction(EnglishAuction)
        cli.type('30')
        cli.type('alice')
        cli.type('bob')
        cli.type(None)
        self.assertIn('Standing bid is 30. alice bids:', cli.get_displayed())
        cli.type(None)
        self.assertEqual(['Standing bid is 30. bob bids:'], cli.get_displayed())
        cli.type(None)
        self.assertEqual(
            'No winner for this auction.',
            cli.get_displayed()[-1]
        )

    def test_vickrey_single_bidder_pays_opening_bid(self):
        cli = make_auction(VickreyAuction)
        cli.type('30')
        cli.type('alice')
        cli.type(None)
        self.assertIn('Opening bid is 30. alice bids:', cli.get_displayed())
        cli.type(60)
        self.assertEqual(
            'Winner is alice. Winning bid is 30.',
            cli.get_displayed()[-1]
        )

    # --- tests en plus, pour aller plus loin ---

    def test_vickrey_example_from_subject(self):
        cli = make_auction(VickreyAuction)
        cli.type('50')
        cli.type('alice')
        cli.type('bob')
        cli.type('carol')
        cli.type(None)
        cli.get_displayed()
        cli.type(60)
        cli.get_displayed()
        cli.type(80)
        cli.get_displayed()
        cli.type(70)
        self.assertEqual(
            'Winner is bob. Winning bid is 70.',
            cli.get_displayed()[-1]
        )

    def test_blind_nobody_bids(self):
        cli = make_auction(BlindAuction)
        cli.type('30')
        cli.type('alice')
        cli.type(None)
        cli.get_displayed()
        cli.type(None)
        self.assertEqual(
            'No winner for this auction.',
            cli.get_displayed()[-1]
        )

    def test_base_auction_loop_not_implemented(self):
        with self.assertRaises(NotImplementedError):
            Auction(cli=object()).auction_loop(30, ['alice'])


if __name__ == "__main__":
    unittest.main()
