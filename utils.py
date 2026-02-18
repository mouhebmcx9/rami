# server/utils.py

def serialize_card(card):
    return str(card)


def serialize_hand(hand):
    return [str(c) for c in hand]
