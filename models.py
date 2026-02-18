# server/models.py

from dataclasses import dataclass
from typing import List


@dataclass
class Card:
    rank: str
    suit: str

    def __str__(self):
        return f"{self.rank}{self.suit}"


@dataclass
class Player:
    # sso_id: str
    id: str
    hand: List[Card]
    score: int = 0
