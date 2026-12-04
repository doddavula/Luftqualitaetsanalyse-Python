
import pandas as pd

# Load measurement data
df = pd.read_json("data/measurements.json")

# Display first five rows
print("\nFirst five rows:")
print(df.head())

# Display dataset information
print("\nDataset information:")
print(df.info())

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Basic statistics
print("\nStatistical summary:")
print(df.describe())


# Measurements grouped by pollutant
print("\nMeasurements per pollutant:")
print(df["parameter"].value_counts())

# Average value per pollutant
print("\nAverage value per pollutant:")
print(df.groupby("parameter")["value"].mean().round(2))

# Minimum and maximum values per pollutant
print("\nMinimum and maximum values:")
print(df.groupby("parameter")["value"].agg(["min", "max"]))

# Measurement units
print("\nUnits per pollutant:")
print(df.groupby("parameter")["unit"].unique())

# Date range
print("\nDate range:")
print("First date:", df["date"].min())
print("Last date:", df["date"].max())


# Data cleaning

# Remove duplicate records
df = df.drop_duplicates()

# Check missing values
df = df.dropna()

# Standardize pollutant names
df["parameter"] = df["parameter"].str.lower().str.strip()

# Sort measurements by date
df = df.sort_values("date")

# Save cleaned dataset
df.to_csv(
    "data/cleaned_measurements.csv",
    index=False,
    encoding="utf-8"
)

print("\nData cleaning completed!")
print("Cleaned records:", len(df))
print("Duplicate records removed and missing values checked.")