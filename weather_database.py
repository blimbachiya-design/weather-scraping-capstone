#task1 import necessary libraries

import pandas as pd
import sqlite3
from pathlib import Path

#task2 define file paths
base_dir = Path(__file__).resolve().parent

csv_path = base_dir / "cleaned_weather_data.csv"
db_path = base_dir / "weather.db"

#task3 load cleaned weather data
df = pd.read_csv(csv_path)

print("Cleaned weather data loaded successfully!")
print(df.to_string(index=False))

#task4 connect to SQlite database
try:
    with sqlite3.connect(db_path) as conn:

        #task5 save dataframe as a SQL table
        df.to_sql(
            "weather_data",
            conn,
            if_exists="replace",
            index=False
        )

        print("\nWeather data saved to SQLite database successfully!")

        #task6 verify the database contents
        tables = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        ).fetchall()

        record_count = conn.execute(
            "SELECT COUNT(*) FROM weather_data"
        ).fetchone()[0]

        print("\nDatabase verification:")
        print("Tables:", tables)
        print("Weather records:", record_count)

except sqlite3.Error as e:
    print(f"Database error: {e}")

