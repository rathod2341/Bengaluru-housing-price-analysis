-- Query 1: Mean and median price by area type
WITH ranked AS (
    SELECT
        area_type,
        price_lakhs,
        ROW_NUMBER() OVER (
            PARTITION BY area_type ORDER BY price_lakhs
        ) AS row_num,
        COUNT(*) OVER (PARTITION BY area_type) AS group_count
    FROM listings
    WHERE price_lakhs IS NOT NULL
)
SELECT
    area_type,
    MAX(group_count) AS priced_listings,
    ROUND(AVG(price_lakhs), 2) AS mean_price_lakhs,
    ROUND(AVG(
        CASE
            WHEN row_num IN ((group_count + 1) / 2,
                             (group_count + 2) / 2)
            THEN price_lakhs
        END
    ), 2) AS median_price_lakhs
FROM ranked
GROUP BY area_type
ORDER BY priced_listings DESC;


--- Query 2: Median price by locality; at least 30 priced listings
WITH ranked AS (
    SELECT
        locations.location_name,
        listings.price_lakhs,
        ROW_NUMBER() OVER (
            PARTITION BY locations.location_id
            ORDER BY listings.price_lakhs
        ) AS row_num,
        COUNT(*) OVER (
            PARTITION BY locations.location_id
        ) AS group_count
    FROM listings
    JOIN locations
        ON listings.location_id = locations.location_id
    WHERE listings.price_lakhs IS NOT NULL
)
SELECT
    location_name,
    MAX(group_count) AS priced_listings,
    ROUND(AVG(
        CASE
            WHEN row_num IN (
                (group_count + 1) / 2,
                (group_count + 2) / 2
            )
            THEN price_lakhs
        END
    ), 2) AS median_price_lakhs
FROM ranked
GROUP BY location_name
HAVING MAX(group_count) >= 30
ORDER BY median_price_lakhs DESC;

-- Query 3: Number of listings in each price band
SELECT
    CASE
        WHEN price_lakhs < 50 THEN 'Below 50 lakh'
        WHEN price_lakhs < 100 THEN '50–99 lakh'
        WHEN price_lakhs < 300 THEN '1–2.99 crore'
        WHEN price_lakhs < 700 THEN '3–6.99 crore'
        ELSE '7 crore and above'
    END AS price_band,
    COUNT(*) AS listings
FROM listings
WHERE price_lakhs IS NOT NULL
GROUP BY price_band
ORDER BY MIN(price_lakhs);


-- Query 4: Mean price by area band for Super built-up Area listings
SELECT
    CASE
        WHEN area_sqft < 1000 THEN 'Under 1,000 sq ft'
        WHEN area_sqft < 2000 THEN '1,000–1,999 sq ft'
        WHEN area_sqft < 4000 THEN '2,000–3,999 sq ft'
        ELSE '4,000 sq ft and above'
    END AS area_band,
    COUNT(*) AS priced_listings,
    ROUND(AVG(price_lakhs), 2) AS mean_price_lakhs
FROM listings
WHERE area_type = 'Super built-up Area'
  AND area_sqft IS NOT NULL
  AND price_lakhs IS NOT NULL
GROUP BY area_band
ORDER BY MIN(area_sqft);


-- Query 5: Listing counts and median price by bedroom count
WITH ranked AS (
    SELECT
        bhk,
        price_lakhs,
        ROW_NUMBER() OVER (
            PARTITION BY bhk ORDER BY price_lakhs
        ) AS row_num,
        COUNT(*) OVER (PARTITION BY bhk) AS group_count
    FROM listings
    WHERE bhk IS NOT NULL
      AND price_lakhs IS NOT NULL
)
SELECT
    bhk,
    MAX(group_count) AS priced_listings,
    ROUND(AVG(
        CASE
            WHEN row_num IN ((group_count + 1) / 2,
                             (group_count + 2) / 2)
            THEN price_lakhs
        END
    ), 2) AS median_price_lakhs
FROM ranked
GROUP BY bhk
ORDER BY bhk;