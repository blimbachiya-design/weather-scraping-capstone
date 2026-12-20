#task1 import necessary libraries

import pandas as pd
import sqlite3
from pathlib import Path

#task2 define file paths
base_dir = Path(__file__).resolve().parent
db_path = base_dir / "weather.db"

csv_files = {
    "raw_weather_data": base_dir / "raw_weather_data.csv",
    "cleaned_weather_data": base_dir / "cleaned_weather_data.csv",
    "test_weather_data": base_dir / "test_weather_data.csv"
}

#task3 connect to SQlite database
try: 
    with sqlite3.connect(db_path) as conn:
        #remove the old table from the previous version
        conn.execute("DROP TABLE IF EXISTS weather_data")

        #task4 import each CSV into its own SQL table

        for table_name, csv_path in csv_files.items():
            #load csv into a Pandas DataFrame
            df = pd.read_csv(csv_path)

            print(f"\nLoading {csv_path.name}")
            print("Rows:", len(df))
            print("Columns:", len(df.columns))

            #save dataframe as a SQL table
            df.to_sql(
                table_name,
                conn,
                if_exists="replace",
                index=False
            )

            print(f"Saved successfully to table: {table_name}")


        #task5 verify database contents
       
        tables = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
        ).fetchall()

        print("\nDATABASE VERIFICATION")
        print("---------------------")

        for table in tables:
            table_name = table[0]

            record_count = conn.execute(
                f'SELECT COUNT(*) FROM "{table_name}"'
            ).fetchone()[0]

            print(f"{table_name}: {record_count} records")

        print("\nAll CSV files imported successfully!")

except (sqlite3.Error, FileNotFoundError, pd.errors.ParserError) as e:
    print(f"Database error: {e}")
