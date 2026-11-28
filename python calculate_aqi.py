
import pandas as pd
import numpy as np
import os

# Create output folder
os.makedirs("data/processed", exist_ok=True)
os.makedirs("output", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("data/processed/aqi_cleaned.csv")

# Pollutant concentration breakpoints and AQI ranges
breakpoints = {
    "PM2.5": [
        (0, 30, 0, 50),
        (31, 60, 51, 100),
        (61, 90, 101, 200),
        (91, 120, 201, 300),
        (121, 250, 301, 400),
        (251, 350, 401, 500)
    ],
    "PM10": [
        (0, 50, 0, 50),
        (51, 100, 51, 100),
        (101, 250, 101, 200),
        (251, 350, 201, 300),
        (351, 430, 301, 400),
        (431, 600, 401, 500)
    ],
    "NO2": [
        (0, 40, 0, 50),
        (41, 80, 51, 100),
        (81, 180, 101, 200),
        (181, 280, 201, 300),
        (281, 400, 301, 400),
        (401, 1000, 401, 500)
    ],
    "SO2": [
        (0, 40, 0, 50),
        (41, 80, 51, 100),
        (81, 380, 101, 200),
        (381, 800, 201, 300),
        (801, 1600, 301, 400),
        (1601, 2000, 401, 500)
    ],
    "CO": [
        (0, 1, 0, 50),
        (1.1, 2, 51, 100),
        (2.1, 10, 101, 200),
        (10.1, 17, 201, 300),
        (17.1, 34, 301, 400),
        (34.1, 50, 401, 500)
    ],
    "O3": [
        (0, 50, 0, 50),
        (51, 100, 51, 100),
        (101, 168, 101, 200),
        (169, 208, 201, 300),
        (209, 748, 301, 400),
        (749, 1000, 401, 500)
    ]
}

# Calculate pollutant sub-index
def calculate_sub_index(value, pollutant):

    for bp_low, bp_high, i_low, i_high in breakpoints[pollutant]:

        if bp_low <= value <= bp_high:

            sub_index = (
                (i_high - i_low) /
                (bp_high - bp_low)
            ) * (value - bp_low) + i_low

            return round(sub_index)

    return np.nan


# Calculate all pollutant sub-indices
pollutants = ["PM2.5", "PM10", "NO2", "SO2", "CO", "O3"]

for pollutant in pollutants:

    df[pollutant + "_AQI"] = df[pollutant].apply(
        lambda value: calculate_sub_index(value, pollutant)
    )


# Overall AQI
aqi_columns = [p + "_AQI" for p in pollutants]

# Require at least 3 pollutant sub-indices for this
# simplified six-pollutant learning implementation.
df["AQI"] = df[aqi_columns].max(
    axis=1,
    skipna=True
)

df.loc[
    df[aqi_columns].notna().sum(axis=1) < 3,
    "AQI"
] = np.nan


# AQI category
def get_aqi_category(aqi):

    if pd.isna(aqi):
        return "Insufficient Data"
    elif aqi <= 50:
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


df["AQI_Category"] = df["AQI"].apply(get_aqi_category)


# Save calculated data
df.to_csv(
    "data/processed/aqi_calculated.csv",
    index=False
)

# Display results
print("\n========== AQI RESULTS ==========")

print(
    df[["date", "city", "AQI", "AQI_Category"]].head(10)
)

print("\nAverage AQI by City:")

city_aqi = (
    df.groupby("city")["AQI"]
    .mean()
    .sort_values(ascending=False)
)

print(city_aqi.round(2))

print("\nAQI Category Counts:")

print(df["AQI_Category"].value_counts())

print("\nHighest AQI Record:")

highest = df.loc[df["AQI"].idxmax()]

print(
    highest[["date", "city", "AQI", "AQI_Category"]]
)

print("\nAQI calculation completed!")
