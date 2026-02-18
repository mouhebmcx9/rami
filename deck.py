# server/deck.py

import random
from models import Card


class Deck:

    def __init__(self):

        ranks = ["A","2","3","4","5","6","7","8","9","10","vallee","moujira","king"]
        suits = ["7ob","trefle","sbata","dinari"]

        self.cards = [
            Card(r,s) for r in ranks for s in suits
        ]

        random.shuffle(self.cards)

    def draw(self):

        if not self.cards:
            return None

        return self.cards.pop()
