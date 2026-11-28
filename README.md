# AQI Analysis Dashboard

## Project Overview

The AQI Analysis Dashboard is a Python-based data analysis and visualization project that explores air pollution patterns across six Indian cities.

The dashboard provides interactive visualizations, pollutant comparisons, AQI calculations, and pollution trend analysis.

**Note:** This project uses simulated air-quality data for educational purposes. It does not represent actual CPCB or government monitoring measurements.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit

## Cities Covered

- Ahmedabad
- Delhi
- Mumbai
- Bengaluru
- Chennai
- Kolkata

## Project Features

- Simulated air-quality dataset generation
- Data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- AQI calculation and category classification
- Daily and monthly pollution trends
- City-wise pollution comparison
- Interactive Streamlit dashboard
- CSV data export

## Project Structure

```text
AQI_Analysis_Dashboard/
├── data/
│   ├── raw/
│   └── processed/
├── output/
├── generate_dataset.py
├── clean_data.py
├── eda.py
├── calculate_aqi.py
├── trend_analysis.py
├── city_comparison.py
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AQI_Analysis_Dashboard
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

Generate the dataset:

```bash
python generate_dataset.py
```

Clean the dataset:

```bash
python clean_data.py
```

Perform exploratory data analysis:

```bash
python eda.py
```

Calculate AQI:

```bash
python calculate_aqi.py
```

Perform trend analysis:

```bash
python trend_analysis.py
```

Compare cities:

```bash
python city_comparison.py
```

Launch the dashboard:

```bash
streamlit run app.py
```

## Dashboard Features

- AQI overview and KPI cards
- City and date filters
- AQI category distribution
- Monthly AQI trend
- City-wise pollution comparison
- Pollutant analysis
- Download filtered data as CSV

## Learning Outcomes

- Python data analysis
- Pandas and NumPy
- Data cleaning
- Statistical analysis
- Data visualization
- AQI calculations
- Interactive dashboard development

## Disclaimer

This is an educational project based on simulated data. Its AQI calculations are simplified and are not suitable for official environmental reporting.
