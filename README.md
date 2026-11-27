# Bengaluru Housing Price Analysis

This project explores how property area and neighbourhood relate to Bengaluru housing listing prices. It also examines how unusually high prices affect summary statistics and presents the findings in an interactive dashboard.

## Research question

How do property size and location relate to Bengaluru home listing prices, and how much do high-priced listings influence the average?

## Dataset

The project uses the Bengaluru House Price dataset downloaded from Kaggle. Add the exact Kaggle dataset URL and creator details before publishing. The original CSV is stored unchanged at `data/raw/Bengaluru_House_Data.csv`.

## Project structure

- `data/raw/` — original dataset
- `data/processed/` — cleaned dataset and records set aside for review
- `notebooks/` — data inspection and analysis
- `proposal/` — project proposal
- `presentation/` — final presentation
- `reports/` — data-quality log, figures, ER diagram, and final report
- `sql/` — database schema and analytical queries
- `src/` — data-cleaning, database-loading, and dashboard scripts

## Setup

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

## Run the project

From the project root, clean the source data:

```bash
python src/clean_data.py
```

Load the cleaned data into the SQLite database:

```bash
python src/load_database.py
```

Launch the Streamlit dashboard:

```bash
python -m streamlit run src/app.py
```

Open `notebooks/01_data_inspection.ipynb` in VS Code to review the data inspection and analysis.

## Current findings

- The raw dataset contains 13,320 rows.
- After setting aside 529 exact duplicate rows, the cleaned dataset contains 12,791 rows.
- Mean listed price: ₹114.32 lakhs; median listed price: ₹73 lakhs.
- Price skewness is 7.95; after natural-log transformation it is 0.81.
- Overall area-price Pearson correlation is 0.049. For Super built-up Area listings, it is 0.627.
- In the Super built-up Area subset, the simple area regression has R² = 0.393. A model including BHK and common locations has R² = 0.430.

These findings describe associations in this dataset; they do not show that area or location causes a particular price.

## Dashboard screening

The dashboard displays listings with 1–10 BHK and an area between 100 and 20,000 sq ft. This is a screening choice for the prototype. It does not change the original or cleaned CSV files.

## Limitations

The dataset contains asking prices, not confirmed sale prices. Some fields are missing, and area measurements combine different concepts, including plot and built-up areas. The analysis and dashboard use selected screening rules, and the regression diagnostics indicate that model results should be interpreted cautiously. The dashboard is an exploratory tool, not a property valuation or price prediction service.