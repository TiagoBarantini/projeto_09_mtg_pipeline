import json

def transform_cards(cards):

    transformed = []

    for card in cards:

        transformed.append({
            "id": card.get("id"),
            "name": card.get("name"),
            "type": card.get("type"),
            "rarity": card.get("rarity"),
            "set_name": card.get("setName"),
            "power": card.get("power"),
            "toughness": card.get("toughness")
        })

    return transformed
