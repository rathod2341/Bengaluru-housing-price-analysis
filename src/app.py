from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(page_title="Bengaluru Housing Insights", layout="wide")

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_FILE = PROJECT_ROOT.parent / "data" / "processed" / "bengaluru_cleaned.csv"

@st.cache_data
def load_data():
    df = pd.read_csv(DATA_FILE)
    df["location"] = df["location"].fillna("Unknown").astype(str).str.strip()
    df["area_type"] = df["area_type"].fillna("Unknown").astype(str).str.strip()
    df["bhk"] = pd.to_numeric(df["bhk"], errors="coerce")
    df["price_lakhs"] = pd.to_numeric(df["price_lakhs"], errors="coerce")
    df["area_sqft"] = pd.to_numeric(df["area_sqft"], errors="coerce")

    # Keep plausible residential listings in the dashboard.
    # This filters only the app's copy; the CSV remains unchanged.
    df = df[
        df["bhk"].between(1, 10)
        & df["area_sqft"].between(100, 20_000)
    ].copy()

    return df


try:
    data = load_data()
except FileNotFoundError:
    st.error(f"Could not find the cleaned dataset here: {DATA_FILE}")
    st.stop()

st.title("Bengaluru Housing Insights")
st.caption("Explore listed asking prices by neighbourhood, bedroom count, and area.")

with st.sidebar:
    st.header("Filters")

    locations = sorted(data["location"].dropna().unique().tolist())
    selected_locations = st.multiselect(
        "Neighbourhoods",
        options=locations,
        default=[],
        help="Leave empty to include all neighbourhoods.",
    )

    bhks = sorted(data["bhk"].dropna().astype(int).unique().tolist())
    selected_bhks = st.multiselect(
        "Bedrooms (BHK)",
        options=bhks,
        default=[],
        help="Leave empty to include all bedroom counts.",
    )

    area_min = int(data["area_sqft"].dropna().min())
    area_max = int(data["area_sqft"].dropna().max())
    area_range = st.slider(
        "Area range (sq ft)",
        min_value=area_min,
        max_value=area_max,
        value=(area_min, area_max),
    )

filtered = data.copy()

if selected_locations:
    filtered = filtered[filtered["location"].isin(selected_locations)]

if selected_bhks:
    filtered = filtered[filtered["bhk"].isin(selected_bhks)]

filtered = filtered[
    filtered["area_sqft"].between(area_range[0], area_range[1])
]

priced = filtered.dropna(subset=["price_lakhs"])

if priced.empty:
    st.warning("No priced listings match these filters. Try changing your selections.")
    st.stop()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Listings", f"{len(filtered):,}")
col2.metric("Listings with prices", f"{len(priced):,}")
col3.metric("Median asking price", f"₹{priced['price_lakhs'].median():,.1f} lakh")
col4.metric("Mean asking price", f"₹{priced['price_lakhs'].mean():,.1f} lakh")

left, right = st.columns(2)

with left:
    st.subheader("Asking price distribution")
    fig_price = px.histogram(
        priced,
        x="price_lakhs",
        nbins=35,
        labels={"price_lakhs": "Asking price (₹ lakhs)", "count": "Listings"},
        color_discrete_sequence=["#2878B5"],
    )
    fig_price.update_layout(yaxis_title="Listings", xaxis_title="Asking price (₹ lakhs)")
    st.plotly_chart(fig_price, use_container_width=True)

with right:
    st.subheader("Area and asking price")
    area_price = priced.dropna(subset=["area_sqft"])
    if len(area_price) > 1:
        fig_area = px.scatter(
            area_price,
            x="area_sqft",
            y="price_lakhs",
            hover_data=["location", "bhk"],
            labels={
                "area_sqft": "Area (sq ft)",
                "price_lakhs": "Asking price (₹ lakhs)",
            },
            color_discrete_sequence=["#E07A3F"],
            opacity=0.55,
        )
        st.plotly_chart(fig_area, use_container_width=True)
    else:
        st.info("Not enough listings with area and price to draw the scatter plot.")

st.subheader("Neighbourhood comparison")
location_summary = (
    priced.groupby("location", as_index=False)
    .agg(
        listings=("price_lakhs", "count"),
        median_price_lakhs=("price_lakhs", "median"),
    )
    .query("listings >= 5")
    .sort_values("median_price_lakhs", ascending=False)
    .head(15)
)

if not location_summary.empty:
    fig_locations = px.bar(
        location_summary.sort_values("median_price_lakhs"),
        x="median_price_lakhs",
        y="location",
        orientation="h",
        labels={
            "median_price_lakhs": "Median asking price (₹ lakhs)",
            "location": "Neighbourhood",
        },
        color_discrete_sequence=["#2A9D8F"],
    )
    st.plotly_chart(fig_locations, use_container_width=True)
else:
    st.info("No neighbourhoods have at least five priced listings under these filters.")

with st.expander("View matching listings"):
    display_columns = [
        column
        for column in ["location", "size", "bhk", "area_sqft", "price_lakhs", "area_type"]
        if column in filtered.columns
    ]
    st.dataframe(
        filtered[display_columns].sort_values("price_lakhs", ascending=False),
        use_container_width=True,
        hide_index=True,
    )

st.caption(
    "Prices are advertised listing prices from the dataset, not confirmed sale prices "
    "or formal property valuations. Results describe this dataset and should not be "
    "read as evidence that area or location causes a particular price."
)