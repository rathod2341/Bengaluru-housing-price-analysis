# Bengaluru Housing Price Analysis

## Abstract

This project analyses Bengaluru housing listings to examine how area and neighbourhood relate to listed prices, and how unusually high prices affect the mean. The cleaned dataset contains 12,791 records after 529 exact duplicate rows were set aside. For the 12,791 records with numeric prices, the mean listing price was ₹114.32 lakhs and the median was ₹73 lakhs. Prices were strongly right-skewed (skewness 7.95; log-price skewness 0.81). The overall area-price Pearson correlation was 0.049, but among Super built-up Area listings it was 0.627 (0.707 at or below the area IQR fence). Regression and outlier analyses were then focused on this more comparable category. These results describe listings in the dataset; they do not establish cause and effect.

## 1. Problem and motivation

Property listings can vary widely in price. A small number of very expensive properties may raise the mean, making it less representative of a typical listing. This project investigates whether property size and neighbourhood are associated with Bengaluru listing prices and compares the mean with the median to understand the influence of high-priced listings.

The research question is:

> How do property size and location relate to Bengaluru home prices, and how much do high-priced listings influence the average?

Here, “distort the average” is examined using the statistical IQR rule. Listings above the IQR upper fence are treated as high-price statistical outliers for comparison; they are not assumed to be errors or confirmed luxury properties.

## 2. Data and database

The analysis uses the Bengaluru House Price dataset downloaded from Kaggle [1]. The original CSV contains 13,320 rows and nine columns: `area_type`, `availability`, `location`, `size`, `society`, `total_sqft`, `bath`, `balcony`, and `price`.

The data is stored in a SQLite database with two tables: `locations` and `listings`. A location can be linked to multiple listings. The ER diagram is provided in `reports/er_diagram.md`; the database schema and analytical queries are in `sql/`. The cleaned file contains 12,791 rows after 529 exact duplicate rows were set aside for review. Prices are numeric for all cleaned rows; some location, BHK, bath, balcony, and area values are missing.

## 3. Data preparation and quality

The raw CSV was kept unchanged. A Python script created separate processed files, extracting numeric `bhk`, `area_sqft`, and `price_lakhs` fields while preserving the raw CSV. Exact duplicate rows (529) were set aside in a separate review file, leaving 12,791 rows in the cleaned dataset.

The `size` field contains forms such as “2 BHK” and “2 Bedroom”; a numeric bedroom count was extracted where possible. `total_sqft` contains single values, ranges, and different units. Ranges were represented by their midpoint and supported units were converted to square feet. One ambiguous area value (“1Grounds”) remains unresolved and is left blank. Missing values were retained rather than guessed.

The dashboard applies a screening filter of 1–10 BHK and 100–20,000 sq ft to focus its display on plausible residential listings. This is a prototype display rule, not a definitive determination that excluded records are errors. The data-quality log records these choices. Statistical outliers are retained for analysis unless a specific comparison states otherwise.

## 4. Methods

The analysis used descriptive statistics—mean, median, quartiles, IQR, and skewness—to summarise listing prices. Histograms were used to inspect the distribution. The IQR upper fence was calculated as Q3 + 1.5 × IQR; listings above it were set aside only for a comparison of summary statistics. Because area measures differ by `area_type`, area-price analysis focuses primarily on Super built-up Area listings, with other area types discussed separately.

Pearson correlation measured the linear association between area and price. An ordinary least squares simple regression model estimated the relationship between area and price. A second model included location as a categorical variable. Regression residuals were plotted to inspect model errors. SQL queries summarised listings and prices by location, area type, price band, and area band.

## 5. Results

### 5.1 Price distribution

Across the 12,791 cleaned listings, the mean price was **₹114.32 lakhs** and the median was **₹73 lakhs**. The first quartile was ₹50 lakhs and the third quartile was ₹121 lakhs, giving an IQR of ₹71 lakhs. The price distribution was strongly right-skewed (skewness **7.95**); applying a natural-log transformation reduced skewness to **0.81**. The mean was ₹41.32 lakhs above the median, consistent with a high-price tail.

![Bengaluru listing price distributions](figures/price_and_log_price_distribution.png)

### 5.2 High-price outlier comparison

The overall price IQR upper fence was **₹227.50 lakhs** (Q3 + 1.5 × IQR, with Q1 ₹50 lakhs, Q3 ₹121 lakhs). The specific count and summary comparison for records above that fence have not yet been supplied, so they should be calculated from the Bengaluru cleaned file before finalising this subsection. The analysis also tested the effect of one high-priced Super built-up listing (Ashok Nagar, 4 BHK, 8,321 sq ft, ₹2,912 lakhs): in the 8,316-record comparison, adding it increased the mean from ₹93.976 lakhs to ₹94.315 lakhs and the standard deviation from ₹112.416 lakhs to ₹116.579 lakhs, while the median changed from ₹65.305 lakhs to ₹65.310 lakhs. This illustrates that a single extreme listing affects the mean and spread more than the median. It does not establish that the listing is erroneous.

### 5.3 Area and price

Across all area types, the area-price Pearson correlation was **0.049** (12,790 records), indicating almost no overall linear association. This pooled result is difficult to interpret because the dataset mixes plot area with built-up and carpet areas. Within Super built-up Area listings, the correlation was **0.627**; when restricting to listings at or below that group’s 2,436 sq ft IQR upper fence, it was **0.707**.

![Bengaluru area and price](figures/bengaluru_super_built_up_area_vs_price.png)

For Super built-up Area listings, the simple regression R² was **0.393** using all 8,317 listings. The estimated association was ₹7.468 lakhs per additional 100 sq ft (approximate 95% CI: ₹7.269–₹7.668 lakhs). Restricting to areas at or below the IQR fence gave R² **0.500** and an estimated ₹9.082 lakhs per additional 100 sq ft (approximate 95% CI: ₹8.879–₹9.284 lakhs).

### 5.4 Location and price

Bengaluru locality medians should be calculated with the saved Query 2 before finalising this section. The currently run locality summary reports means (not medians): for localities with at least 30 priced listings, Malleshwaram had the highest mean at ₹359.88 lakhs (56 listings), followed by Rajaji Nagar at ₹327.69 lakhs (107 listings) and Indira Nagar at ₹288.33 lakhs (43 listings). Whitefield had 524 listings and a mean of ₹129.66 lakhs. These means can be influenced by high-priced listings.

![Bengaluru neighbourhood comparison](figures/bengaluru_neighbourhood_price_comparison.png)

The multiple regression used area, BHK, and the 15 most common locations, grouping less common locations as “Other.” For all 8,317 Super built-up Area listings, R² was **0.430** (adjusted R² **0.429**) and the area association was ₹6.451 lakhs per additional 100 sq ft (approximate 95% CI: ₹6.214–₹6.689 lakhs). Within the area IQR fence (7,729 listings), R² was **0.542** (adjusted R² **0.541**) and the estimate was ₹8.941 lakhs per additional 100 sq ft (approximate 95% CI: ₹8.666–₹9.215 lakhs). These are observational associations, not evidence of causation.

### 5.5 Database summaries

SQL summaries for Super built-up listings showed mean prices increasing across area bands: ₹38.29 lakhs for under 1,000 sq ft (1,006 listings), ₹74.05 lakhs for 1,000–1,999 sq ft (6,308), ₹233.46 lakhs for 2,000–3,999 sq ft (878), and ₹590.51 lakhs for 4,000 sq ft and above (125). By price band, there were 3,074 listings below ₹50 lakhs, 5,531 at ₹50–99 lakhs, 3,399 at ₹1–2.99 crore, 665 at ₹3–6.99 crore, and 122 at ₹7 crore or above. Area-type means also differed: Super built-up Area median ₹65.31 lakhs (8,317 listings), Built-up Area median ₹70 lakhs (2,398), Plot Area median ₹140 lakhs (1,989), and Carpet Area median ₹70 lakhs (87). These groups use different area concepts and should not be treated as directly equivalent.

## 6. Regression diagnostics

The multiple regression residuals had skewness **4.05** and excess kurtosis **281.94**, indicating strongly non-normal, heavy-tailed errors. The residual plots show a widening spread and several large residuals, suggesting non-constant error variance and less consistent fit for expensive listings. The location-adjusted model also had a large condition number. Coefficients, confidence intervals, and R² should be interpreted cautiously. Neither model is a causal explanation or a formal valuation tool.

![Bengaluru regression diagnostics](figures/bengaluru_regression_diagnostics.png)

## 7. Limitations and future work

The data contains asking prices, not confirmed sale prices, and may not represent the entire Bengaluru market. It contains missing values and inconsistent area formats. The `total_sqft` field combines plots and different built-area definitions; converting units does not make these concepts fully comparable. Location names may have inconsistent spelling. The dashboard uses an explicit 1–10 BHK and 100–20,000 sq ft screen, which affects what users see. The area IQR fence and the selected high-price listing are analytical comparison choices, not proof of invalid records.

Regression residuals are heavy-tailed and heteroscedastic, and the models explain only part of price variation. The project does not provide a reliable price prediction or property valuation. Future work could standardise locality labels, separate plot and built-area listings more carefully, calculate the full high-price IQR comparison, and test alternative screening rules.

## 8. Conclusion

In this Bengaluru dataset, asking prices were strongly right-skewed: the mean (₹114.32 lakhs) exceeded the median (₹73 lakhs). Area-price patterns depended on area type; the overall correlation was weak, while Super built-up listings showed a stronger positive association. Locality and BHK were also associated with price, although regression diagnostics call for caution. The prototype helps users explore these dataset patterns, but results are not confirmed sale prices, causal effects, or formal valuations.

## References

[1] Kaggle (n.d.) *Bengaluru House Price Data*. Kaggle. Dataset downloaded for this project. Add the exact Kaggle dataset URL and creator details here before submission.

## AI-tool disclosure

ChatGPT was used to help plan the analysis, explain Python and SQL steps, troubleshoot code, and draft or interpret project text. The project author ran the code, reviewed the outputs, and is responsible for checking and editing the final work.