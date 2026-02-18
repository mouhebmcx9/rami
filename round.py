# server/round.py

from deck import Deck
from config import HAND_SIZE
from rules import RamiRules


class Round:

    def __init__(self, players):

        self.players = players
        self.turn = 0

        self.deck = Deck()
        self.discard = []

        self.melds = []

        self.deal()
        self.start_discard()


    def deal(self):

        for _ in range(HAND_SIZE):
            for p in self.players:
                p.hand.append(self.deck.draw())


    def start_discard(self):

        self.discard.append(self.deck.draw())


    def current_player(self):

        return self.players[self.turn]


    def draw(self, player, from_discard=False):

        if from_discard and self.discard:
            card = self.discard.pop()
        else:
            card = self.deck.draw()

        if card:
            player.hand.append(card)


    def discard_card(self, player, card):

        player.hand.remove(card)
        self.discard.append(card)


    def can_meld(self, cards):

        return (
            RamiRules.is_set(cards) or
            RamiRules.is_sequence(cards)
        )


    def place_meld(self, player, cards):

        # Check cards in hand
        for c in cards:
            if c not in player.hand:
                return False, "Card not in hand"

        # Validate meld
        if not self.can_meld(cards):
            return False, "Invalid meld"

        # Remove cards
        for c in cards:
            player.hand.remove(c)

        # Add to table
        self.melds.append(cards)

        return True, "OK"


    def next_turn(self):

        self.turn = (self.turn + 1) % len(self.players)
