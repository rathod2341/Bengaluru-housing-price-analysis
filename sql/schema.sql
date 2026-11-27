PRAGMA foreign_keys = ON;

DROP TABLE IF EXISTS listings;
DROP TABLE IF EXISTS locations;

CREATE TABLE locations (
    location_id INTEGER PRIMARY KEY,
    location_name TEXT NOT NULL UNIQUE
);

CREATE TABLE listings (
    listing_id INTEGER PRIMARY KEY,
    area_type TEXT,
    availability TEXT,
    location_id INTEGER,
    size TEXT,
    society TEXT,
    total_sqft_text TEXT,
    area_sqft REAL,
    bhk REAL,
    bath REAL,
    balcony REAL,
    price_lakhs REAL,
    FOREIGN KEY (location_id) REFERENCES locations(location_id)
);

CREATE INDEX idx_listings_location ON listings(location_id);
CREATE INDEX idx_listings_area_type ON listings(area_type);