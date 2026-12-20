import sqlite3
import pandas as pd
import streamlit as st  # Importing the Streamlit library
import plotly.express as px
import plotly.graph_objects as go

#page setup
st.set_page_config(
    page_title="Weather Dashboard",
    page_icon="🌤️",
    layout="wide"
)

#load cleaned weather data from SQLite
@st.cache_data
def load_data():
    conn = sqlite3.connect("weather.db")
    df = pd.read_sql_query(
        "SELECT * FROM cleaned_weather_data",
        conn
    )
    conn.close()
    return df


df = load_data()

#dashboard title
st.title("🌤️ Weather Dashboard")
st.write(
    "Explore current weather conditions and forecast measurements "
    "from the scraped weather data."
)

if df.empty:
    st.warning("No weather data is available in the database.")
    st.stop()

#select a city
cities = sorted(df["City"].dropna().unique())
selected_city = st.selectbox("Choose a city", cities)

weather = df[df["City"] == selected_city].iloc[0]

# Location and report information
st.subheader(f"{weather['City']}, {weather['Country']}")
st.caption(
    f"Weather condition: {weather['Condition']} | "
    f"Observation: {weather['Latest_Report']}"
)

#summary metrics
col1, col2, col3, col4 = st.columns(4)

col1.metric("Temperature", f"{weather['Temperature']}°")
col2.metric("Feels Like", f"{weather['Feels_Like']}°")
col3.metric("Humidity", f"{weather['Humidity']}%")
col4.metric("Wind Speed", f"{weather['Wind_Speed']} mph")

st.divider()

#visualization 1: Temperature comparison
st.subheader("1. Temperature Comparison")

temperature_data = pd.DataFrame({
    "Measurement": ["Temperature", "Feels Like", "Dew Point"],
    "Degrees": [
        weather["Temperature"],
        weather["Feels_Like"],
        weather["Dew_Point"]
    ]
})

fig_temperature = px.bar(
    temperature_data,
    x="Measurement",
    y="Degrees",
    color="Measurement",
    title="Current Temperature Measurements",
    labels={"Degrees": "Temperature (°F)"}
)

st.plotly_chart(fig_temperature, use_container_width=True)

#visualization 2: Forecast range
st.subheader("2. Forecast High and Low")

forecast_data = pd.DataFrame({
    "Forecast": ["Low", "High"],
    "Temperature": [
        weather["Forecast_Low"],
        weather["Forecast_High"]
    ]
})

fig_forecast = px.bar(
    forecast_data,
    x="Forecast",
    y="Temperature",
    color="Forecast",
    title="Forecast Temperature Range",
    labels={"Temperature": "Temperature (°F)"}
)

st.plotly_chart(fig_forecast, use_container_width=True)

#visualization 3: Interactive weather measurement
st.subheader("3. Explore Weather Measurements")

measurements = {
    "Temperature": "Temperature",
    "Feels Like": "Feels_Like",
    "Humidity": "Humidity",
    "Dew Point": "Dew_Point",
    "Wind Speed": "Wind_Speed"
}

selected_measurement = st.selectbox(
    "Choose a measurement to explore",
    list(measurements.keys())
)

column = measurements[selected_measurement]
value = weather[column]

fig_measurement = go.Figure(
    go.Indicator(
        mode="gauge+number",
        value=value,
        title={"text": selected_measurement},
        gauge={"axis": {"visible": True}}
    )
)

st.plotly_chart(fig_measurement, use_container_width=True)

#additional weather details
st.subheader("Additional Weather Details")
st.write(f"**Wind Direction:** {weather['Wind_Direction']}")
st.write(f"**Forecast:** {weather['Forecast']}")
st.write(f"**Location:** {weather['Location']}")
st.caption(
    "Note: This dashboard displays the latest observation stored "
    "in the local database. It does not automatically refresh "
    "from a live weather service."
)
