
import pandas as pd
import numpy as np
from pathlib import Path

# Make results reproducible
np.random.seed(42)

# Create project directories
Path("data/raw").mkdir(parents=True, exist_ok=True)
Path("data/processed").mkdir(parents=True, exist_ok=True)
Path("output").mkdir(parents=True, exist_ok=True)

# Cities and their illustrative pollution baselines
cities = {
    "Ahmedabad": {
        "state": "Gujarat",
        "pm25": 65,
        "pm10": 120,
        "no2": 35,
        "so2": 15,
        "co": 1.2,
        "o3": 30
    },
    "Delhi": {
        "state": "Delhi",
        "pm25": 110,
        "pm10": 190,
        "no2": 50,
        "so2": 20,
        "co": 2.0,
        "o3": 35
    },
    "Mumbai": {
        "state": "Maharashtra",
        "pm25": 45,
        "pm10": 90,
        "no2": 30,
        "so2": 12,
        "co": 0.9,
        "o3": 28
    },
    "Bengaluru": {
        "state": "Karnataka",
        "pm25": 35,
        "pm10": 70,
        "no2": 25,
        "so2": 10,
        "co": 0.7,
        "o3": 25
    },
    "Chennai": {
        "state": "Tamil Nadu",
        "pm25": 40,
        "pm10": 80,
        "no2": 28,
        "so2": 11,
        "co": 0.8,
        "o3": 27
    },
    "Kolkata": {
        "state": "West Bengal",
        "pm25": 75,
        "pm10": 135,
        "no2": 40,
        "so2": 18,
        "co": 1.5,
        "o3": 32
    }
}

# Generate daily dates for one year
dates = pd.date_range(
    start="2025-01-01",
    end="2025-12-31",
    freq="D"
)

records = []

for city, details in cities.items():

    for date in dates:

        # Simulated seasonal variation
        seasonal_factor = (
            1 + 0.15 * np.sin(
                2 * np.pi * date.dayofyear / 365
            )
        )

        record = {
            "date": date,
            "city": city,
            "state": details["state"],

            "PM2.5": round(
                max(1, np.random.normal(
                    details["pm25"] * seasonal_factor, 10
                )), 2
            ),

            "PM10": round(
                max(1, np.random.normal(
                    details["pm10"] * seasonal_factor, 20
                )), 2
            ),

            "NO2": round(
                max(1, np.random.normal(
                    details["no2"], 5
                )), 2
            ),

            "SO2": round(
                max(1, np.random.normal(
                    details["so2"], 3
                )), 2
            ),

            "CO": round(
                max(0.1, np.random.normal(
                    details["co"], 0.2
                )), 2
            ),

            "O3": round(
                max(1, np.random.normal(
                    details["o3"], 5
                )), 2
            ),

            "data_source": "SIMULATED"
        }

        records.append(record)

# Convert records into DataFrame
df = pd.DataFrame(records)

# Save dataset
output_path = "data/raw/aqi_data.csv"
df.to_csv(output_path, index=False)

print("AQI dataset generated successfully!")
print("Total records:", len(df))
print("\nFirst five records:")
print(df.head())

print("\nDataset information:")
print(df.info())

print("\nSaved to:", output_path)
