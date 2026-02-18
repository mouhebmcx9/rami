# server/rules.py

from models import Card


class RamiRules:

    @staticmethod
    def is_set(cards):
        ranks = {c.rank for c in cards}
        return len(ranks) == 1 and len(cards) >= 3


    @staticmethod
    def is_sequence(cards):

        order = {
            "A":1,"2":2,"3":3,"4":4,"5":5,"6":6,
            "7":7,"8":8,"9":9,"10":10,"J":11,"Q":12,"K":13
        }

        suits = {c.suit for c in cards}

        if len(suits) != 1:
            return False

        values = sorted(order[c.rank] for c in cards)

        return all(
            values[i]+1 == values[i+1]
            for i in range(len(values)-1)
        )
