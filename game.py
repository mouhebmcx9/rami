# server/game.py

from round import Round
from config import MAX_SCORE


class Game:

    def __init__(self, players):

        self.players = players
        self.round = Round(players)


    def new_round(self):

        self.round = Round(self.players)


    def is_over(self):

        return any(
            p.score >= MAX_SCORE
            for p in self.players
        )
