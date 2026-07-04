import streamlit as st # pyright: ignore[reportMissingImports]
from weather import get_weather, get_forecast
import matplotlib.pyplot as plt # type: ignore

st.title("🌦️ Real-Time Weather App")

city = st.text_input("Enter City Name")

unit = st.radio("Select Unit", ["Celsius", "Fahrenheit"])
unit_api = "metric" if unit == "Celsius" else "imperial"

if st.button("Get Weather"):

    current = get_weather(city, unit_api)

    if current.get("cod") != 200:
        st.error("City not found")
    else:
        st.subheader("Current Weather")

        st.write("Temperature:", current["main"]["temp"])
        st.write("Humidity:", current["main"]["humidity"])
        st.write("Sunrise:", current["sys"]["sunrise"])
        st.write("Sunset:", current["sys"]["sunset"])

        forecast = get_forecast(city, unit_api)

        temps = []
        times = []

        for item in forecast["list"][:10]:
            temps.append(item["main"]["temp"])
            times.append(item["dt_txt"])

        fig, ax = plt.subplots()
        ax.plot(times, temps)
        plt.xticks(rotation=45)

        st.pyplot(fig)