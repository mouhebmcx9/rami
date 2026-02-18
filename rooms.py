# server/rooms.py

from game import Game
from models import Player


class RoomManager:

    def __init__(self):

        self.waiting = []
        self.rooms = {}


    def join(self, pid):

        self.waiting.append(pid)

        if len(self.waiting) >= 2:

            ids = self.waiting[:2]
            self.waiting = self.waiting[2:]

            players = [
                Player(i, [])
                for i in ids
            ]

            game = Game(players)

            room_id = "_".join(ids)

            self.rooms[room_id] = game

            return room_id

        return None
