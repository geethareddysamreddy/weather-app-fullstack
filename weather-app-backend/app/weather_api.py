import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENWEATHER_API_KEY")
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
GEO_URL = "https://api.openweathermap.org/geo/1.0/direct"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

def get_weather(city_name: str):
    params = {"q": city_name, "appid": API_KEY, "units": "metric"}
    response = requests.get(WEATHER_URL, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": f"Could not retrieve weather data for {city_name}. Please check the city name and try again."}

def geocode_location(location_name: str):
    """Resolve a location string to lat/lon + canonical name. Returns None if not found."""
    params = {"q": location_name, "limit": 1, "appid": API_KEY}
    response = requests.get(GEO_URL, params=params)
    if response.status_code == 200:
        results = response.json()
        if results:
            place = results[0]
            name_parts = [place.get("name")]
            if place.get("state"):
                name_parts.append(place["state"])
            if place.get("country"):
                name_parts.append(place["country"])
            return {
                "resolved_name": ", ".join(name_parts),
                "lat": place["lat"],
                "lon": place["lon"]
            }
    return None


def get_forecast(city_name: str):
    params = {"q": city_name, "appid": API_KEY, "units": "metric"}
    response = requests.get(FORECAST_URL, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": f"Could not retrieve forecast for {city_name}."}


def get_weather_by_coords(lat: float, lon: float):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {"lat": lat, "lon": lon, "appid": API_KEY, "units": "metric"}
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Could not retrieve weather for your location."}