# Entity Relationship Diagram

```mermaid
erDiagram
    LOCATIONS ||--o{ LISTINGS : contains

    LOCATIONS {
        INTEGER location_id PK
        TEXT location_name UK
    }

    LISTINGS {
        INTEGER listing_id PK
        INTEGER location_id FK
        TEXT area_type
        TEXT availability
        TEXT size
        TEXT society
        TEXT total_sqft_text
        REAL area_sqft
        REAL bhk
        REAL bath
        REAL balcony
        REAL price_lakhs
    }
```