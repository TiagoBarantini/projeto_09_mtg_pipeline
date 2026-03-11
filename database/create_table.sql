CREATE TABLE IF NOT EXISTS mtg_cards (
    id TEXT PRIMARY KEY,
    name TEXT,
    type TEXT,
    rarity TEXT,
    set_name TEXT,
    power TEXT,
    toughness TEXT,
    collected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
