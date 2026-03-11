import psycopg2
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

def load_cards(cards):

    conn = psycopg2.connect(
        host=os.getenv("POSTGRES_HOST"),
        database=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        port=os.getenv("POSTGRES_PORT")
    )

    cursor = conn.cursor()

    for card in cards:

        cursor.execute("""
        INSERT INTO mtg_cards
        (id, name, type, rarity, set_name, power, toughness, collected_at)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
        ON CONFLICT (id) DO NOTHING
        """, (
            card["id"],
            card["name"],
            card["type"],
            card["rarity"],
            card["set_name"],
            card["power"],
            card["toughness"],
            datetime.now()
        ))

    conn.commit()
    cursor.close()
    conn.close()
