
#task 1: import necessary libraries
import pandas as pd

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By

#task2: set up the webdriver

driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install())
)

#task3: open the almaty weather page

driver.get("https://www.timeanddate.com/weather/kazakstan/almaty")

print("Page title:", driver.title)

#task4: extract current temperature

temperature = driver.find_element(
    By.CLASS_NAME, "h2"
).text

print("Current temperature:", temperature)

#task5: extract weather condition

condition = driver.find_element(
    By.ID, "cur-weather"
).get_attribute("title")

print("Current weather condition:", condition)

#task 6: inspect additional weather details

qlook = driver.find_element(By.ID, "qlook")

weather_details = qlook.find_elements(
    By.TAG_NAME, "p"
)

details_text = weather_details[1].text

details_lines = details_text.splitlines()

feels_like = details_lines[0].split(":", 1)[1].strip()
forecast = details_lines[1].split(":", 1)[1].strip()
wind = details_lines[2].split(":", 1)[1].strip()

print("Feels like:", feels_like)
print("Forecast:", forecast)
print("Wind:", wind)

#task7: inspect additional weather details

page_source = driver.page_source

for label in ["Humidity", "Dew Point", "Latest Report"]:
    position = page_source.find(label)

    print(f"\nSearching for {label}:")

    if position != -1:
        print(page_source[position - 150:position + 250])
    else:
        print(f"{label} not found in page source.")

#task8: extract humidity, dew point, and latest report

humidity = driver.find_element(
    By.XPATH, "//th[normalize-space()='Humidity:']/following-sibling::td"
).text

dew_point = driver.find_element(
    By.XPATH, "//th[normalize-space()='Dew Point:']/following-sibling::td"
).text

latest_report = driver.find_element(
    By.XPATH, "//th[normalize-space()='Latest Report:']/following-sibling::td"
).text

#task9: organize the extracted data into a pandas DataFrame

# Extract location and current time
location = driver.find_element(
    By.XPATH, "//th[normalize-space()='Location:']/following-sibling::td"
).text

current_time = driver.find_element(By.ID, "wtct").text

# Create a dictionary containing all scraped data
weather_data = {
    "City": ["Almaty"],
    "Country": ["Kazakhstan"],
    "Location": [location],
    "Temperature": [temperature],
    "Condition": [condition],
    "Feels_Like": [feels_like],
    "Forecast": [forecast],
    "Wind": [wind],
    "Humidity": [humidity],
    "Dew_Point": [dew_point],
    "Current_Time": [current_time],
    "Latest_Report": [latest_report]
}

# Convert dictionary into a DataFrame
weather_df = pd.DataFrame(weather_data)

# Display the dataset
print("\nRaw Weather Dataset:")
print(weather_df.to_string(index=False))

# Save raw data to CSV
weather_df.to_csv("raw_weather_data.csv", index=False)

print("\nRaw weather data saved successfully!")

print("Humidity:", humidity)
print("Dew point:", dew_point)
print("Latest report:", latest_report)

#keep browser open to inspect the page
input("Press Enter to close the browser...")
driver.quit()