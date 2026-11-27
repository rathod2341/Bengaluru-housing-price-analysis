from pathlib import Path
import re

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "Bengaluru_House_Data.csv"
OUTPUT_DIR = ROOT / "data" / "processed"


def parse_area_sqft(value):
    """Convert recognised area formats to square feet; leave unknown units for review."""
    if pd.isna(value):
        return None

    text = str(value).strip().lower().replace(",", "")

    # Use the midpoint for ranges such as "2100 - 2850".
    range_match = re.fullmatch(r"(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)", text)
    if range_match:
        return (float(range_match.group(1)) + float(range_match.group(2))) / 2

    number_match = re.search(r"\d+(?:\.\d+)?", text)
    if not number_match:
        return None

    amount = float(number_match.group())

    if re.search(r"acres?", text):
        return amount * 43560
    if re.search(r"gunthas?|guntas?", text):
        return amount * 1089
    if re.search(r"cents?", text):
        return amount * 435.6
    if re.search(r"perch(?:es)?", text):
        return amount * 272.25
    if re.search(r"sq\.?\s*(meter|metre)s?|sqm", text):
        return amount * 10.7639
    if re.search(r"sq\.?\s*(yard)s?|sqyd", text):
        return amount * 9
    if re.search(r"sq\.?\s*(ft|feet)|sqft", text) or text.replace(".", "", 1).isdigit():
        return amount

    return None


def main():
    original = pd.read_csv(RAW_FILE)
    duplicates = original[original.duplicated(keep="first")].copy()
    df = original.drop_duplicates().copy()

    df["area_sqft"] = df["total_sqft"].apply(parse_area_sqft)
    df["bhk"] = pd.to_numeric(
        df["size"].astype("string").str.extract(r"(\d+(?:\.\d+)?)")[0],
        errors="coerce",
    )
    df["price_lakhs"] = df["price"]

    unparsed_area = df[
        df["total_sqft"].notna() & df["area_sqft"].isna()
    ].copy()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_DIR / "bengaluru_cleaned.csv", index=False)
    duplicates.to_csv(OUTPUT_DIR / "bengaluru_duplicates_for_review.csv", index=False)
    unparsed_area.to_csv(
        OUTPUT_DIR / "bengaluru_area_parse_review.csv", index=False
    )

    print("Original rows:", len(original))
    print("Exact duplicate rows set aside:", len(duplicates))
    print("Rows in cleaned file:", len(df))
    print("Area values needing review:", len(unparsed_area))
    print("\nMissing values in analysis fields:")
    print(
        df[["location", "bhk", "bath", "balcony", "area_sqft", "price_lakhs"]]
        .isna()
        .sum()
    )
    print("\nExamples of area values needing review:")
    print(unparsed_area["total_sqft"].drop_duplicates().head(15).to_list())


if __name__ == "__main__":
    main()