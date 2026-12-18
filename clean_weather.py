#task1: import pandas
import pandas as pd

#task2: load raw weather data from CSV file
df = pd.read_csv("raw_weather_data.csv")

#display original dataset
print("Before Cleaning:")
print(df.to_string(index=False))
print("\nOriginal data information:")

df.info()

#task3: clean the dataset by handling missing and duplicate values
df = df.replace(["", "N/A", "n/a", "unknown"], pd.NA)

missing_before = df.isnull().sum().sum()
duplicates_before = df.duplicated().sum()

df = df.drop_duplicates()

#task4: clean and convert numeric measurements
df["Temperature"] = pd.to_numeric(
    df["Temperature"].str.extract(r"(-?\d+(?:\.\d+)?)")[0], 
    errors="coerce"
)

df["Feels_Like"] = pd.to_numeric(
    df["Feels_Like"].str.extract(r"(-?\d+(?:\.\d+)?)")[0],
    errors="coerce"
)

df["Dew_Point"] = pd.to_numeric(
    df["Dew_Point"].str.extract(r"(-?\d+(?:\.\d+)?)")[0],
    errors="coerce"
)

df["Humidity"] = pd.to_numeric(
    df["Humidity"].str.extract(r"(\d+(?:\.\d+)?)")[0],
    errors="coerce"
)

# Separate forecast high and low temperatures
forecast_values = df["Forecast"].str.extract(
    r"(-?\d+(?:\.\d+)?)\s*/\s*(-?\d+(?:\.\d+)?)"
)

df["Forecast_High"] = pd.to_numeric(
    forecast_values[0], errors="coerce"
)

df["Forecast_Low"] = pd.to_numeric(
    forecast_values[1], errors="coerce"
)

# Extract wind speed and direction
df["Wind_Speed"] = pd.to_numeric(
    df["Wind"].str.extract(r"(\d+(?:\.\d+)?)\s*mph")[0],
    errors="coerce"
)

df["Wind_Direction"] = df["Wind"].str.extract(
    r"from\s+(.+)"
)[0]

#standardize text fields
df["Condition"] = df["Condition"].str.strip().str.rstrip(".")

# Task 5: Save cleaned dataset
df.to_csv("cleaned_weather_data.csv", index=False)

# Task 6: Display cleaning results
print("\nAFTER CLEANING:")
print(df.to_string(index=False))

missing_after = df.isnull().sum().sum()

print("\nCleaning Summary:")
print("Missing values before cleaning:", missing_before)
print("Missing values after cleaning:", missing_after)
print("Duplicate rows before cleaning:", duplicates_before)
print("Duplicate rows after cleaning:", df.duplicated().sum())
print("Cleaned dataset saved successfully!")
