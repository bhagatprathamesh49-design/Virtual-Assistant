#https://search.brave.com/search?q=weather+panchgani
#user_agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36
# span id = id="wob_tm"

import requests
import speech_to_text

def weather(api_key: str, city: str) -> str:
    """Fetch current weather for a given city using OpenWeatherMap API."""
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"  # Celsius
    }
    response = requests.get(base_url, params=params)
    data = response.json()

    if response.status_code == 200:
        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"]
        return f"Temperature in {city}: {temp}°C\nCondition: {desc}"
    else:
        return f"Error: {data.get('message', 'Unable to fetch weather')}"


