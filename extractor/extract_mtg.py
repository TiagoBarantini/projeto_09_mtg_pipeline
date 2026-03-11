import sys
import os
import requests

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pipeline.transform_mtg import transform_cards
from pipeline.load_mtg import load_cards

API_URL = "https://api.magicthegathering.io/v1/cards"


def extract_all_cards():

    page = 1
    page_size = 100
    all_cards = []

    while True:

        print(f"Coletando página {page}")

        params = {
            "page": page,
            "pageSize": page_size
        }

        response = requests.get(API_URL, params=params)
        data = response.json()

        cards = data.get("cards", [])

        if not cards:
            break

        all_cards.extend(cards)

        page += 1

    return all_cards


def main():

    cards = extract_all_cards()

    print(f"Total de cartas coletadas: {len(cards)}")

    transformed = transform_cards(cards)

    load_cards(transformed)


if __name__ == "__main__":
    main()
