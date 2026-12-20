## Weather Scraping and Data cleaning capstone project #2

### Project overview

This project uses Selenium to scrape weather information from Time and Date for Almaty, Kazakhstan. The scraped weather data is saved as a raw CSV file. A separate python program uses pandas to clean and transform the data, handle missing values, and duplicates and save a cleaned dataset. 

The technologies that were used for this were Python, selenium, chrome WebDriver, WebDriver manager, pandas, CSV. 

### Project structure: 
weather-scraping-capstone/
│
├── scrape_weather.py
├── clean_weather.py
├── raw_weather_data.csv
├── cleaned_weather_data.csv
├── requirements.txt
└── README.md
└── .gitignore

### Data Source 
The project collects weather information from: 
Time and Date - Almaty Weather (link)
https://www.timeanddate.com/weather/kazakstan/almaty

Selenium was used to access the webpage and locate the weather information through its HTML elements.



### Setup instructions: 

1. Clone the repository 

 
       git clone https://github.com/blimbachiya-design/weather-scraping-capstone.git
       cd weather-scraping-capstone

2. Create a Virtual Environment


For Windows PowerShell:

    python -m venv .venv
    .\.venv\Scripts\Activate.ps1


3. Install Dependencies

Install the required Python packages:

    pip install -r requirements.txt

The required packages include:
- pandas
- selenium
- webdriver-manager

A compatible installation of Google Chrome is also required.

### Running the project: 

Step 1: Scrape Weather Data

Run: 

    python scrape_weather.py

The program:
1. Opens Chrome using Selenium.
2. Navigates to the Almaty weather webpage.
3. Extracts the current weather information.
4. Organizes the collected information into a pandas DataFrame.
5. Saves the original scraped data to raw_weather_data.csv.

Step 2: Clean the Weather Data

Run:

    python clean_weather.py

The cleaning program:

1. Loads the raw CSV file using pandas.
2. Displays the original dataset.
3. Checks for missing values and duplicate records.
4. Replaces missing-value markers.
5. Removes duplicate rows.
6. Converts temperature, humidity, and dew point measurements into numeric values. 
7. Separates forecast high and low temperatures.
8. Extracts wind speed and direction.
9. Standardizes weather condition text.
10. Saves the cleaned dataset to cleaned_weather_data.csv.

The program also displays the dataset before and after cleaning to demonstrate the transformations.

### Data Cleaning and Transformation

The raw dataset initially stores weather measurements as strings because the website includes units and descriptive text.

Raw Value                      Cleaned Value

18 °F                               18
9 °F                                  9
86%                                 86
14 °F                                14
19 / 9 °F                           High: 19, Low: 9
6 mph from Northwest    Speed: 6, Direction: Northwest

The cleaned dataset makes these measurements easier to analyze and use in future data-processing tasks.

### Output Flies
    raw_weather_data.csv
Contains the original weather information collected from the webpage before cleaning.

    cleaned_weather_data.csv

Contains the processed weather information with standardized text and numeric measurement columns.

### Notes and limitations

- The dataset represents a snapshot of weather conditions at the time the scraper runs.
- Weather information may change between scraping sessions.
- The scraper is designed to collect data from one location: Almaty, Kazakhstan.
- Website HTML structures may change, which could require updates to the Selenium selectors.
- Missing values are preserved when a measurement cannot be extracted rather than being replaced with invented values.

### Future Development: 

Since this project is part of a larger capstone project, future development may include storing weather data in a SQLite database, querying the collected information, and building a Streamlit dashboard to visualize weather trends.

### Created as part of the Code the Dream Python 26.4 course capstone project. 

### Week 11: Interactive Weather Dashboard
The final stage of this capstone project uses Streamlit and Plotly to create an interactive dashboard using weather data stored in the SQLite database.

### Dashboard features: 

The dashboard includes three visualizations:

1. **Temperature Comparison:** Compares current temperature, feels-like temperature, and dew point.
2. **Forecast High and Low:** Visualizes the forecast temperature range.
3. **Interactive Weather Measurements:** Uses a dropdown selector to explore temperature, feels-like temperature, humidity, dew point, and wind speed through an interactive gauge.

The dashboard also displays summary metrics, including temperature, humidity, wind speed, weather conditions, and wind direction.

### Technologies that were used: 
- Python
- Streamlit
- Plotly
- Pandas
- SQLite

### Running the dashboard

 After activating the virtual environment and installing dependencies, run:

    streamlit run app.py

The dashboard will open locally in a web browser at:

    http://localhost:8501

### Data Source and limitations:

The dashboard reads weather information from the `cleaned_weather_data` table in `weather.db`.

The current dataset contains a weather observation for Almaty, Kazakhstan. The visualizations reflect the available stored data and do not represent a live weather feed.

#### Future Development

Future improvements could include collecting weather observations over multiple dates, adding more cities, and visualizing historical weather trends.