import requests

API_KEY = "4fb7aa5ffb5999df89a1e81971252dc8"

def get_weather(city, unit="metric"):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units={unit}"
    return requests.get(url).json()

def get_forecast(city, unit="metric"):
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units={unit}"
    return requests.get(url).json()