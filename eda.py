
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output folder
os.makedirs("output", exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("data/processed/aqi_cleaned.csv")

# Convert date column
df["date"] = pd.to_datetime(df["date"])

pollutants = ["PM2.5", "PM10", "NO2", "SO2", "CO", "O3"]

# --------------------------------
# 1. Dataset Overview
# --------------------------------

print("\n========== DATASET OVERVIEW ==========")

print("Total records:", len(df))
print("Total cities:", df["city"].nunique())
print("Date range:", df["date"].min(), "to", df["date"].max())

print("\nStatistical Summary:")
print(df[pollutants].describe())

# Save statistical summary
df[pollutants].describe().to_csv(
    "output/statistical_summary.csv"
)

# --------------------------------
# 2. City-wise Average Pollution
# --------------------------------

print("\n========== CITY-WISE POLLUTION ==========")

city_avg = df.groupby("city")[pollutants].mean().round(2)

print(city_avg)

city_avg.to_csv("output/city_wise_average.csv")

# --------------------------------
# 3. Monthly Average Pollution
# --------------------------------

print("\n========== MONTHLY POLLUTION ==========")

df["month"] = df["date"].dt.month

monthly_avg = (
    df.groupby("month")[pollutants]
    .mean()
    .round(2)
)

print(monthly_avg)

monthly_avg.to_csv("output/monthly_average.csv")

# --------------------------------
# 4. Highest and Lowest PM2.5
# --------------------------------

print("\n========== PM2.5 ANALYSIS ==========")

highest = df.loc[df["PM2.5"].idxmax()]
lowest = df.loc[df["PM2.5"].idxmin()]

print("\nHighest PM2.5:")
print(highest[["date", "city", "PM2.5"]])

print("\nLowest PM2.5:")
print(lowest[["date", "city", "PM2.5"]])

# --------------------------------
# 5. City-wise PM2.5 Bar Chart
# --------------------------------

plt.figure(figsize=(10, 6))

sns.barplot(
    data=df,
    x="city",
    y="PM2.5",
    estimator="mean",
    errorbar=None
)

plt.title("Average PM2.5 by City")
plt.xlabel("City")
plt.ylabel("Average PM2.5 (µg/m³)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("output/city_pm25.png")
plt.close()

# --------------------------------
# 6. Monthly PM2.5 Line Chart
# --------------------------------

plt.figure(figsize=(10, 6))

sns.lineplot(
    data=monthly_avg.reset_index(),
    x="month",
    y="PM2.5",
    marker="o"
)

plt.title("Monthly Average PM2.5")
plt.xlabel("Month")
plt.ylabel("Average PM2.5 (µg/m³)")
plt.xticks(range(1, 13))
plt.grid(True)
plt.tight_layout()

plt.savefig("output/monthly_pm25.png")
plt.close()

# --------------------------------
# 7. Pollutant Distribution
# --------------------------------

plt.figure(figsize=(10, 6))

sns.boxplot(data=df[pollutants])

plt.title("Pollutant Distribution")
plt.ylabel("Concentration")
plt.tight_layout()

plt.savefig("output/pollutant_distribution.png")
plt.close()

# --------------------------------
# 8. Correlation Heatmap
# --------------------------------

plt.figure(figsize=(9, 6))

correlation = df[pollutants].corr()

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Pollutant Correlation Heatmap")
plt.tight_layout()

plt.savefig("output/pollutant_correlation.png")
plt.close()

print("\nEDA completed successfully!")
print("Check the output folder for CSV files and charts.")
