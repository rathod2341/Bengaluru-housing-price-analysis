# Project Proposal: Bengaluru Housing Price Analysis

## Problem and motivation

Housing listings in Bengaluru vary widely in price. A small number of very expensive listings may raise the average, so the mean may not represent a typical listing well. This project will explore how property area and neighbourhood relate to listed prices, and how high-priced listings affect summary statistics.

## Dataset

The project uses the Bengaluru House Price dataset downloaded from Kaggle. Add the exact Kaggle dataset URL and creator details before submission.

The original CSV is stored unchanged at `data/raw/Bengaluru_House_Data.csv`. It contains listing details such as area type, availability, location, size, total square feet, bathrooms, balconies, society, and price. Area values include ranges and different units that need to be standardised.

## Main question

How do property size and location relate to Bengaluru home listing prices, and how much do high-priced listings influence the average?

## Proposed solution

The project will provide an interactive Bengaluru Housing Insights dashboard. Users will be able to filter listings by neighbourhood, bedroom count, and area, then explore asking-price summaries, price distributions, area-price patterns, and neighbourhood comparisons. The dashboard is an exploratory tool; it will not provide formal property valuations or claim to predict confirmed sale prices.

## Planned methods

- Inspect the raw dataset and record missing values, duplicates, and unusual formats.
- Convert bedroom counts, areas, and prices to usable numeric fields where possible.
- Keep the original CSV unchanged and document cleaning decisions.
- Summarise prices using the mean, median, mode, quartiles, IQR, and skewness.
- Use charts to explore price distributions, area-price relationships, and neighbourhood differences.
- Compare area-price associations within comparable area types, especially Super built-up Area listings.
- Fit linear regression models and inspect their residuals.
- Examine how high-priced listings and area outliers affect summary statistics.
- Create a SQLite database schema and at least five SQL queries.
- Build and review the interactive Streamlit dashboard.

## Expected results

The analysis will test whether larger properties and some neighbourhoods tend to have higher asking prices, and whether high-priced listings raise the mean relative to the median. It will also assess how results differ across area types and when unusual records are examined separately. These are expectations to test, not conclusions.

## Data-quality plan

Check for missing values, exact duplicates, inconsistent area units, ranges, malformed values, and implausible records. Record each preparation and screening decision in the data-quality log. Retain the raw CSV unchanged and keep records set aside for review in separate files.

The dashboard’s current screening limits are 1–10 BHK and 100–20,000 sq ft. These are prototype analysis filters, not proof that every excluded record is invalid.

## Limitations

The dataset contains asking prices, not necessarily completed sale prices. Area measurements include different concepts, such as plot area and built-up area, so they are not always directly comparable. Some values are missing or inconsistent, and neighbourhood names may have spelling variations. Findings describe this dataset and should not be treated as a complete measure of Bengaluru’s housing market, causal evidence, or formal property valuations.