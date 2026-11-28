
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output folder
os.makedirs("output", exist_ok=True)

# Load AQI dataset
df = pd.read_csv("data/processed/aqi_calculated.csv")

# Convert date
df["date"] = pd.to_datetime(df["date"])

# Sort data
df = df.sort_values("date")

# --------------------------------
# 1. Daily Average AQI
# --------------------------------

daily_aqi = (
    df.groupby("date")["AQI"]
    .mean()
    .reset_index()
)

daily_aqi.to_csv(
    "output/daily_aqi_trend.csv",
    index=False
)

print("\nDaily AQI Trend:")
print(daily_aqi.head())

# --------------------------------
# 2. Monthly Average AQI
# --------------------------------

df["month"] = df["date"].dt.month

monthly_aqi = (
    df.groupby("month")["AQI"]
    .mean()
    .reset_index()
)

monthly_aqi.columns = ["Month", "Average_AQI"]

monthly_aqi.to_csv(
    "output/monthly_aqi_trend.csv",
    index=False
)

print("\nMonthly Average AQI:")
print(monthly_aqi)

# --------------------------------
# 3. Yearly Average AQI
# --------------------------------

df["year"] = df["date"].dt.year

yearly_aqi = (
    df.groupby("year")["AQI"]
    .mean()
    .reset_index()
)

yearly_aqi.columns = ["Year", "Average_AQI"]

yearly_aqi.to_csv(
    "output/yearly_aqi_trend.csv",
    index=False
)

print("\nYearly Average AQI:")
print(yearly_aqi)

# --------------------------------
# 4. Most Polluted Month
# --------------------------------

highest_month = monthly_aqi.loc[
    monthly_aqi["Average_AQI"].idxmax()
]

lowest_month = monthly_aqi.loc[
    monthly_aqi["Average_AQI"].idxmin()
]

print("\nMost Polluted Month:")
print(highest_month)

print("\nLeast Polluted Month:")
print(lowest_month)

# --------------------------------
# 5. City-wise Monthly AQI
# --------------------------------

city_monthly = (
    df.groupby(["city", "month"])["AQI"]
    .mean()
    .reset_index()
)

city_monthly.to_csv(
    "output/city_monthly_aqi.csv",
    index=False
)

# --------------------------------
# 6. Daily AQI Trend Chart
# --------------------------------

plt.figure(figsize=(12, 6))

sns.lineplot(
    data=daily_aqi,
    x="date",
    y="AQI"
)

plt.title("Daily Average AQI Trend")
plt.xlabel("Date")
plt.ylabel("Average AQI")
plt.xticks(rotation=30)
plt.grid(True)
plt.tight_layout()

plt.savefig("output/daily_aqi_trend.png")
plt.close()

# --------------------------------
# 7. Monthly AQI Chart
# --------------------------------

plt.figure(figsize=(10, 6))

sns.barplot(
    data=monthly_aqi,
    x="Month",
    y="Average_AQI",
    errorbar=None
)

plt.title("Monthly Average AQI")
plt.xlabel("Month")
plt.ylabel("Average AQI")
plt.tight_layout()

plt.savefig("output/monthly_aqi_trend.png")
plt.close()

# --------------------------------
# 8. City-wise Monthly Heatmap
# --------------------------------

heatmap_data = city_monthly.pivot(
    index="city",
    columns="month",
    values="AQI"
)

plt.figure(figsize=(12, 6))

sns.heatmap(
    heatmap_data,
    annot=True,
    fmt=".1f",
    cmap="YlOrRd"
)

plt.title("City-wise Monthly AQI Heatmap")
plt.xlabel("Month")
plt.ylabel("City")
plt.tight_layout()

plt.savefig("output/city_monthly_heatmap.png")
plt.close()

# --------------------------------
# 9. PM2.5 and PM10 Trend
# --------------------------------

pollution_trend = (
    df.groupby("month")[["PM2.5", "PM10"]]
    .mean()
    .reset_index()
)

pollution_trend.to_csv(
    "output/pollutant_monthly_trend.csv",
    index=False
)

plt.figure(figsize=(10, 6))

plt.plot(
    pollution_trend["month"],
    pollution_trend["PM2.5"],
    marker="o",
    label="PM2.5"
)

plt.plot(
    pollution_trend["month"],
    pollution_trend["PM10"],
    marker="o",
    label="PM10"
)

plt.title("Monthly PM2.5 and PM10 Trend")
plt.xlabel("Month")
plt.ylabel("Concentration (µg/m³)")
plt.xticks(range(1, 13))
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("output/pollutant_monthly_trend.png")
plt.close()

# --------------------------------
# 10. Rolling Average
# --------------------------------

daily_aqi["Rolling_Average"] = (
    daily_aqi["AQI"]
    .rolling(window=7, min_periods=1)
    .mean()
)

daily_aqi.to_csv(
    "output/daily_aqi_with_rolling_average.csv",
    index=False
)

print("\nTrend analysis completed successfully!")
print("Check the output folder.")
