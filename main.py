# server/main.py

import json
import asyncio

from fastapi import FastAPI, WebSocket, WebSocketDisconnect

from rooms import RoomManager
from utils import serialize_hand


app = FastAPI()

rooms = RoomManager()
connections = {}


@app.websocket("/ws/{pid}")
async def socket(ws: WebSocket, pid: str):

    await ws.accept()
    connections[pid] = ws

    try:

        room = None

        while not room:

            room = rooms.join(pid)

            if not room:
                await ws.send_text(json.dumps({"type":"waiting"}))
                await asyncio.sleep(1)

        game = rooms.rooms[room]
        rnd = game.round


        await ws.send_text(json.dumps({
            "type":"start",
            "hand": serialize_hand(
                next(p.hand for p in rnd.players if p.id == pid)
            )
        }))


        while True:

            data = json.loads(await ws.receive_text())

            player = next(
                p for p in rnd.players if p.id == pid
            )


            if data["type"] == "draw":

                rnd.draw(player, data.get("discard", False))


            elif data["type"] == "discard":

                card = next(
                    c for c in player.hand
                    if str(c) == data["card"]
                )

                rnd.discard_card(player, card)
                rnd.next_turn()


            state = {
                "turn": rnd.current_player().id,
                "discard": str(rnd.discard[-1])
            }


            for p in rnd.players:

                await connections[p.id].send_text(
                    json.dumps({
                        "type":"update",
                        "hand": serialize_hand(p.hand),
                        "state": state
                    })
                )


    except WebSocketDisconnect:

        del connections[pid]
