
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output folder
os.makedirs("output", exist_ok=True)

# Load calculated AQI dataset
df = pd.read_csv("data/processed/aqi_calculated.csv")

# Convert date
df["date"] = pd.to_datetime(df["date"])

# Pollutants
pollutants = ["PM2.5", "PM10", "NO2", "SO2", "CO", "O3"]

# --------------------------------
# 1. City-wise Average AQI
# --------------------------------

city_aqi = (
    df.groupby("city")["AQI"]
    .mean()
    .round(2)
    .reset_index()
)

city_aqi = city_aqi.sort_values(
    "AQI", ascending=False
)

print("\n========== CITY-WISE AQI ==========")
print(city_aqi)

city_aqi.to_csv(
    "output/city_aqi_comparison.csv",
    index=False
)

# --------------------------------
# 2. City-wise Pollutant Comparison
# --------------------------------

city_pollution = (
    df.groupby("city")[pollutants]
    .mean()
    .round(2)
)

print("\n========== POLLUTANT COMPARISON ==========")
print(city_pollution)

city_pollution.to_csv(
    "output/city_pollution_comparison.csv"
)

# --------------------------------
# 3. Most and Least Polluted Cities
# --------------------------------

most_polluted = city_aqi.iloc[0]
least_polluted = city_aqi.iloc[-1]

print("\nMost Polluted City:")
print(most_polluted)

print("\nLeast Polluted City:")
print(least_polluted)

# --------------------------------
# 4. City Ranking
# --------------------------------

city_aqi["Rank"] = range(1, len(city_aqi) + 1)

print("\n========== CITY RANKING ==========")
print(city_aqi)

city_aqi.to_csv(
    "output/city_ranking.csv",
    index=False
)

# --------------------------------
# 5. AQI Category Distribution
# --------------------------------

category_distribution = pd.crosstab(
    df["city"],
    df["AQI_Category"]
)

print("\n========== AQI CATEGORY DISTRIBUTION ==========")
print(category_distribution)

category_distribution.to_csv(
    "output/aqi_category_distribution.csv"
)

# --------------------------------
# 6. AQI Comparison Bar Chart
# --------------------------------

plt.figure(figsize=(10, 6))

sns.barplot(
    data=city_aqi,
    x="city",
    y="AQI",
    errorbar=None
)

plt.title("Average AQI Comparison by City")
plt.xlabel("City")
plt.ylabel("Average AQI")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("output/city_aqi_comparison.png")
plt.close()

# --------------------------------
# 7. PM2.5 Comparison
# --------------------------------

pm25_data = (
    df.groupby("city")["PM2.5"]
    .mean()
    .reset_index()
    .sort_values("PM2.5", ascending=False)
)

plt.figure(figsize=(10, 6))

sns.barplot(
    data=pm25_data,
    x="city",
    y="PM2.5",
    errorbar=None
)

plt.title("Average PM2.5 Comparison")
plt.xlabel("City")
plt.ylabel("PM2.5 (µg/m³)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("output/city_pm25_comparison.png")
plt.close()

# --------------------------------
# 8. PM10 Comparison
# --------------------------------

pm10_data = (
    df.groupby("city")["PM10"]
    .mean()
    .reset_index()
    .sort_values("PM10", ascending=False)
)

plt.figure(figsize=(10, 6))

sns.barplot(
    data=pm10_data,
    x="city",
    y="PM10",
    errorbar=None
)

plt.title("Average PM10 Comparison")
plt.xlabel("City")
plt.ylabel("PM10 (µg/m³)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("output/city_pm10_comparison.png")
plt.close()

# --------------------------------
# 9. Multiple Pollutant Comparison
# --------------------------------

pollution_plot = (
    city_pollution.reset_index()
    .melt(
        id_vars="city",
        var_name="Pollutant",
        value_name="Concentration"
    )
)

plt.figure(figsize=(12, 6))

sns.barplot(
    data=pollution_plot,
    x="city",
    y="Concentration",
    hue="Pollutant"
)

plt.title("Pollutant Concentration Comparison")
plt.xlabel("City")
plt.ylabel("Concentration (raw units)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("output/all_pollutants_comparison.png")
plt.close()

# --------------------------------
# 10. Category Distribution Chart
# --------------------------------

category_plot = (
    df.groupby(["city", "AQI_Category"])
    .size()
    .reset_index(name="Records")
)

plt.figure(figsize=(12, 6))

sns.barplot(
    data=category_plot,
    x="city",
    y="Records",
    hue="AQI_Category"
)

plt.title("AQI Category Distribution by City")
plt.xlabel("City")
plt.ylabel("Number of Days")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig("output/category_distribution.png")
plt.close()

print("\nCity comparison completed successfully!")
print("Check the output folder.")
