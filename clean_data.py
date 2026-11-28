
import pandas as pd
import numpy as np
from pathlib import Path

# Create output directories
Path("data/processed").mkdir(
    parents=True, exist_ok=True
)

Path("output").mkdir(
    parents=True, exist_ok=True
)

# Load original dataset
df = pd.read_csv("data/raw/aqi_data.csv")

print("\n========== ORIGINAL DATASET ==========")

print("\nFirst five records:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn information:")
df.info()

print("\nStatistical summary:")
print(df.describe())

# Define pollutant columns
pollutants = [
    "PM2.5",
    "PM10",
    "NO2",
    "SO2",
    "CO",
    "O3"
]

# Check required columns
required_columns = [
    "date",
    "city",
    "state",
    *pollutants
]

missing_columns = [
    col for col in required_columns
    if col not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )

# Record original dataset quality
original_rows = len(df)

print("\nMissing values before cleaning:")
print(df.isnull().sum())

print("\nDuplicate records before cleaning:")
print(df.duplicated().sum())

# Remove duplicate records
df = df.drop_duplicates()

# Convert date column
df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

# Clean text columns
df["city"] = df["city"].astype("string").str.strip()
df["state"] = df["state"].astype("string").str.strip()

# Remove records with invalid dates or missing city/state
df = df.dropna(
    subset=["date", "city", "state"]
)

df = df[
    (df["city"] != "") &
    (df["state"] != "")
].copy()

# Convert pollutant columns to numeric
for col in pollutants:
    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )

# Negative pollutant concentrations are invalid
for col in pollutants:
    df.loc[df[col] < 0, col] = np.nan

# Fill missing pollutant values using city-wise median
for col in pollutants:

    df[col] = df.groupby("city")[col].transform(
        lambda values: values.fillna(values.median())
    )

    # Fallback if a city's values are all missing
    df[col] = df[col].fillna(df[col].median())

# Sort records
df = df.sort_values(
    ["city", "date"]
).reset_index(drop=True)

# Save cleaned dataset
df.to_csv(
    "data/processed/aqi_cleaned.csv",
    index=False
)

# Create data quality report
report = pd.DataFrame({
    "Metric": [
        "Original Records",
        "Cleaned Records",
        "Removed Records",
        "Remaining Missing Values",
        "Remaining Duplicate Records"
    ],

    "Value": [
        original_rows,
        len(df),
        original_rows - len(df),
        int(df.isnull().sum().sum()),
        int(df.duplicated().sum())
    ]
})

report.to_csv(
    "output/data_quality_report.csv",
    index=False
)

print("\n========== CLEANED DATASET ==========")

print("\nFirst five cleaned records:")
print(df.head())

print("\nMissing values after cleaning:")
print(df.isnull().sum())

print("\nDuplicate records after cleaning:")
print(df.duplicated().sum())

print("\nFinal dataset shape:")
print(df.shape)

print("\nData quality report:")
print(report)

print("\nCleaned dataset saved successfully!")
print("File: data/processed/aqi_cleaned.csv")
