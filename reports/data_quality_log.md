# Bengaluru Housing Data Quality Log

This log records issues found in the original dataset and how they are handled during preparation. The raw file at `data/raw/Bengaluru_House_Data.csv` is kept unchanged.

| Issue | Check and finding | Current handling |
|---|---|---|
| Missing values in raw data | The original dataset contains 13,320 rows. Missing values include `location` (1), `size` (16), `society` (5,502), `bath` (73), and `balcony` (609). | Keep missing values. Analyses use only the fields they require; missing society names are not needed for the current analysis. |
| Duplicate rows | The initial check found 529 exact duplicate rows. | Set duplicates aside for review. The cleaned dataset contains 12,791 rows; the raw CSV remains unchanged. |
| Bedroom count stored as text | The `size` field contains values such as “2 BHK” and “2 Bedroom”. Sixteen rows have no usable bedroom count. | Extract a numeric `bhk` value where possible. Leave missing or unparseable values blank. |
| Mixed area formats | `total_sqft` includes numeric values, ranges, and units such as square metres, acres, cents, guntha, and perch. | Convert supported values to square feet. For ranges, use the midpoint. One value (`1Grounds`) remains unresolved and is left blank for review. |
| Missing neighbourhoods | One row has a missing `location`. | Keep the location missing rather than guessing. |
| Dashboard screening limits | The dashboard displays listings with 1–10 BHK and areas from 100 to 20,000 sq ft. | Apply these limits inside the dashboard only. They do not alter the cleaned CSV or database and should be described as analysis filters, not proof that every excluded listing is invalid. |

## Notes

- The original CSV is not modified.
- The cleaned dataset is saved at `data/processed/bengaluru_cleaned.csv`.
- Exact duplicate rows are saved separately at `data/processed/bengaluru_duplicates_for_review.csv`.
- The unresolved area value is recorded at `data/processed/bengaluru_area_parse_review.csv`.
- The cleaned file contains 12,791 rows. Analysis fields include `bhk`, `area_sqft`, and `price_lakhs`.
- Update this log if further checks identify additional data-quality issues.