
import streamlit as st
import pandas as pd
import plotly.express as px
import os

# --------------------------------
# 1. Page Configuration
# --------------------------------

st.set_page_config(
    page_title="AQI Analysis Dashboard",
    page_icon="🌍",
    layout="wide"
)

# --------------------------------
# 2. Load Dataset
# --------------------------------

@st.cache_data
def load_data():

    file_path = "data/processed/aqi_calculated.csv"

    if not os.path.exists(file_path):
        return None

    data = pd.read_csv(file_path)

    data["date"] = pd.to_datetime(
        data["date"],
        errors="coerce"
    )

    data["AQI"] = pd.to_numeric(
        data["AQI"],
        errors="coerce"
    )

    data = data.dropna(subset=["date", "city", "AQI"])

    return data


df = load_data()

if df is None:
    st.error(
        "AQI dataset not found. "
        "Please run calculate_aqi.py first."
    )
    st.stop()

if df.empty:
    st.warning("No valid AQI records found.")
    st.stop()

# --------------------------------
# 3. Dashboard Title
# --------------------------------

st.title("🌍 AQI Analysis Dashboard")

st.markdown(
    "### Air Quality Monitoring and Pollution Analysis"
)

st.caption(
    "Learning project | Simulated air-quality dataset | 2025"
)

st.divider()

# --------------------------------
# 4. Sidebar Filters
# --------------------------------

st.sidebar.header("Dashboard Filters")

cities = sorted(df["city"].dropna().unique())

selected_cities = st.sidebar.multiselect(
    "Select Cities",
    options=cities,
    default=cities
)

min_date = df["date"].min().date()
max_date = df["date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if len(selected_dates) != 2:
    st.warning("Please select both a start date and end date.")
    st.stop()

start_date, end_date = selected_dates

if start_date > end_date:
    st.error("Start date cannot be after end date.")
    st.stop()

# --------------------------------
# 5. Apply Filters
# --------------------------------

filtered_df = df[
    (df["city"].isin(selected_cities)) &
    (df["date"].dt.date >= start_date) &
    (df["date"].dt.date <= end_date)
].copy()

if filtered_df.empty:
    st.warning("No records found for the selected filters.")
    st.stop()

# --------------------------------
# 6. KPI Cards
# --------------------------------

st.subheader("Air Quality Overview")

total_records = len(filtered_df)
total_cities = filtered_df["city"].nunique()
average_aqi = filtered_df["AQI"].mean()
highest_aqi = filtered_df["AQI"].max()
lowest_aqi = filtered_df["AQI"].min()

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Total Records",
    f"{total_records:,}"
)

col2.metric(
    "Total Cities",
    total_cities
)

col3.metric(
    "Average AQI",
    f"{average_aqi:.1f}"
)

col4.metric(
    "Highest AQI",
    f"{highest_aqi:.0f}"
)

col5.metric(
    "Lowest AQI",
    f"{lowest_aqi:.0f}"
)

st.divider()


# --------------------------------
# Additional AQI Insights
# --------------------------------

st.subheader("🌍 Air Quality Insights")

# Most polluted city
city_avg = (
    filtered_df.groupby("city")["AQI"]
    .mean()
    .sort_values(ascending=False)
)

most_polluted_city = city_avg.index[0]
least_polluted_city = city_avg.index[-1]

col1, col2 = st.columns(2)

with col1:
    st.info(
        f"Most polluted city: {most_polluted_city}"
    )

with col2:
    st.success(
        f"Lowest average AQI: {least_polluted_city}"
    )

# AQI category classification
def get_category(aqi):

    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Satisfactory"
    elif aqi <= 200:
        return "Moderate"
    elif aqi <= 300:
        return "Poor"
    elif aqi <= 400:
        return "Very Poor"
    else:
        return "Severe"

average_category = get_category(average_aqi)

st.metric(
    "Overall AQI Category",
    average_category
)


# --------------------------------
# 7. AQI Category Distribution
# --------------------------------

st.subheader("AQI Category Distribution")

category_counts = (
    filtered_df["AQI_Category"]
    .value_counts()
    .reset_index()
)

category_counts.columns = [
    "AQI Category",
    "Records"
]

fig_category = px.pie(
    category_counts,
    names="AQI Category",
    values="Records",
    hole=0.4,
    title="Distribution of AQI Categories"
)

st.plotly_chart(
    fig_category,
    use_container_width=True
)

st.divider()

# --------------------------------
# 8. City-wise AQI Comparison
# --------------------------------

st.subheader("City-wise AQI Comparison")

city_aqi = (
    filtered_df.groupby("city")["AQI"]
    .mean()
    .reset_index()
    .sort_values("AQI", ascending=False)
)

fig_city = px.bar(
    city_aqi,
    x="city",
    y="AQI",
    color="AQI",
    title="Average AQI by City",
    labels={
        "city": "City",
        "AQI": "Average AQI"
    },
    text_auto=".1f"
)

st.plotly_chart(
    fig_city,
    use_container_width=True
)

st.divider()

# --------------------------------
# 9. Monthly AQI Trend
# --------------------------------

st.subheader("Monthly AQI Trend")

filtered_df["Month"] = (
    filtered_df["date"].dt.to_period("M").astype(str)
)

monthly_aqi = (
    filtered_df.groupby("Month")["AQI"]
    .mean()
    .reset_index()
)

fig_monthly = px.line(
    monthly_aqi,
    x="Month",
    y="AQI",
    markers=True,
    title="Monthly Average AQI"
)

fig_monthly.update_layout(
    xaxis_title="Month",
    yaxis_title="Average AQI"
)

st.plotly_chart(
    fig_monthly,
    use_container_width=True
)

st.divider()

# --------------------------------
# 10. Pollutant Analysis
# --------------------------------

st.subheader("Pollutant Analysis")

pollutant = st.selectbox(
    "Select Pollutant",
    ["PM2.5", "PM10", "NO2", "SO2", "CO", "O3"]
)

pollution_by_city = (
    filtered_df.groupby("city")[pollutant]
    .mean()
    .reset_index()
    .sort_values(pollutant, ascending=False)
)

fig_pollutant = px.bar(
    pollution_by_city,
    x="city",
    y=pollutant,
    color=pollutant,
    title=f"Average {pollutant} by City",
    text_auto=".2f"
)

st.plotly_chart(
    fig_pollutant,
    use_container_width=True
)

st.divider()




# --------------------------------
# Monthly Pollutant Comparison
# --------------------------------

st.subheader("Monthly Pollutant Comparison")

filtered_df["Month"] = (
    filtered_df["date"].dt.strftime("%b")
)

monthly_pollutants = (
    filtered_df.groupby("Month")[
        ["PM2.5", "PM10", "NO2"]
    ]
    .mean()
    .reset_index()
)

fig_monthly_pollutants = px.line(
    monthly_pollutants,
    x="Month",
    y=["PM2.5", "PM10", "NO2"],
    markers=True,
    title="Monthly Pollutant Concentration"
)

st.plotly_chart(
    fig_monthly_pollutants,
    use_container_width=True
)


# --------------------------------
# 11. AQI Trend by City
# --------------------------------

st.subheader("City-wise AQI Trend")

city_trend = (
    filtered_df.groupby(
        ["date", "city"]
    )["AQI"]
    .mean()
    .reset_index()
)

fig_trend = px.line(
    city_trend,
    x="date",
    y="AQI",
    color="city",
    title="Daily AQI Trend by City"
)

st.plotly_chart(
    fig_trend,
    use_container_width=True
)

st.divider()

# --------------------------------
# 12. Filtered Dataset
# --------------------------------

st.subheader("Filtered AQI Dataset")

display_columns = [
    "date",
    "city",
    "AQI",
    "AQI_Category",
    "PM2.5",
    "PM10",
    "NO2",
    "SO2",
    "CO",
    "O3"
]

st.dataframe(
    filtered_df[display_columns],
    use_container_width=True,
    hide_index=True
)

# --------------------------------
# 13. Download CSV
# --------------------------------

csv_data = filtered_df[display_columns].to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="📥 Download Filtered Dataset",
    data=csv_data,
    file_name="filtered_aqi_data.csv",
    mime="text/csv"
)

# --------------------------------
# 14. Footer
# --------------------------------

st.divider()

st.caption(
    "AQI Analysis Dashboard | Python | Pandas | Streamlit | Plotly"
)

st.caption(
    "Educational demonstration using simulated data. "
    "Not an official air-quality monitoring service."
)
