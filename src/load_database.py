from pathlib import Path
import sqlite3

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
CSV_FILE = ROOT / "data" / "processed" / "bengaluru_cleaned.csv"
SCHEMA_FILE = ROOT / "sql" / "schema.sql"
DB_FILE = ROOT / "data" / "bengaluru_housing.db"


def db_value(value):
    """Convert pandas missing values to SQLite NULL."""
    return None if pd.isna(value) else value


df = pd.read_csv(CSV_FILE)

# Match cleaned location values to the normalized locations table.
df["location"] = df["location"].astype("string").str.strip()
df.loc[df["location"] == "", "location"] = pd.NA

locations = sorted(df["location"].dropna().unique().tolist())
location_ids = {name: i for i, name in enumerate(locations, start=1)}

with sqlite3.connect(DB_FILE) as connection:
    connection.execute("PRAGMA foreign_keys = ON")
    connection.executescript(SCHEMA_FILE.read_text(encoding="utf-8"))

    connection.executemany(
        "INSERT INTO locations (location_id, location_name) VALUES (?, ?)",
        [(location_ids[name], name) for name in locations],
    )

    rows = []
    for listing_id, row in enumerate(df.to_dict("records"), start=1):
        location = row.get("location")
        if pd.isna(location):
            location_id = None
        else:
            location_id = location_ids.get(str(location).strip())

        rows.append((
            listing_id,
            db_value(row.get("area_type")),
            db_value(row.get("availability")),
            location_id,
            db_value(row.get("size")),
            db_value(row.get("society")),
            db_value(row.get("total_sqft")),
            db_value(row.get("area_sqft")),
            db_value(row.get("bhk")),
            db_value(row.get("bath")),
            db_value(row.get("balcony")),
            db_value(row.get("price_lakhs")),
        ))

    connection.executemany(
        """
        INSERT INTO listings (
            listing_id, area_type, availability, location_id, size, society,
            total_sqft_text, area_sqft, bhk, bath, balcony, price_lakhs
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        rows,
    )

print(f"Database created: {DB_FILE}")
print(f"Listings loaded: {len(rows)}")
print(f"Locations loaded: {len(locations)}")