#task1 import pandas
import pandas as pd

#task2 load test weather data
df = pd.read_csv("test_weather_data.csv")

print("BEFORE CLEANING:")
print(df.to_string(index=False))

#task3 handle missing-value markers
df = df.replace(["", "N/A", "n/a", "unknown", "Unknown"], pd.NA)

missing_before = df.isnull().sum().sum()
duplicates_before = df.duplicated().sum()

print("\nMissing values before cleaning:", missing_before)
print("Duplicate rows before cleaning:", duplicates_before)

#task4 remove duplicate rows
df = df.drop_duplicates()

#task5 convert temperature measurements
for column in ["Temperature", "Feels_Like", "Dew_Point"]:
    df[column] = pd.to_numeric(
        df[column].str.extract(r"(-?\d+(?:\.\d+)?)")[0],
        errors="coerce"
    )

#task6 convert humidity
df["Humidity"] = pd.to_numeric(
    df["Humidity"].str.extract(r"(\d+(?:\.\d+)?)")[0],
    errors="coerce"
)

#task7 extract forecast high and low
forecast_values = df["Forecast"].str.extract(
    r"(-?\d+(?:\.\d+)?)\s*/\s*(-?\d+(?:\.\d+)?)"
)

df["Forecast_High"] = pd.to_numeric(forecast_values[0], errors="coerce")
df["Forecast_Low"] = pd.to_numeric(forecast_values[1], errors="coerce")

#task8 extract wind speed and direction
df["Wind_Speed"] = pd.to_numeric(
    df["Wind"].str.extract(r"(\d+(?:\.\d+)?)\s*mph")[0],
    errors="coerce"
)

df["Wind_Direction"] = df["Wind"].str.extract(r"from\s+(.+)")[0]

#task9 display cleaning results
missing_after = df.isnull().sum().sum()

print("\nAFTER CLEANING:")
print(df.to_string(index=False))

print("\nCLEANING SUMMARY:")
print("Missing values before:", missing_before)
print("Missing values after:", missing_after)
print("Duplicates before:", duplicates_before)
print("Duplicates after:", df.duplicated().sum())
