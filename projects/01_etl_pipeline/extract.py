"""Extract weather data from Open-Meteo API."""

import json
from pathlib import Path

import requests

API_URL = "https://api.open-meteo.com/v1/forecast"

CITIES = [
    {"name": "Ho Chi Minh City", "latitude": 10.82, "longitude": 106.63},
    {"name": "Hanoi", "latitude": 21.03, "longitude": 105.85},
    {"name": "Da Nang", "latitude": 16.07, "longitude": 108.22},
]

OUTPUT_DIR = Path(__file__).parent / "data" / "raw"


def extract_weather(cities: list[dict]) -> list[dict]:
    """Fetch 7-day weather forecast for each city."""
    results = []
    for city in cities:
        params = {
            "latitude": city["latitude"],
            "longitude": city["longitude"],
            "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum,windspeed_10m_max,relative_humidity_2m_mean",
            "timezone": "Asia/Ho_Chi_Minh",
            "forecast_days": 7,
        }
        response = requests.get(API_URL, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
        data["city"] = city["name"]
        results.append(data)
    return results


def save_raw(data: list[dict]) -> Path:
    """Save raw JSON response to file."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = OUTPUT_DIR / "weather_raw.json"
    with open(output_path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Saved raw data to {output_path}")
    return output_path


if __name__ == "__main__":
    raw_data = extract_weather(CITIES)
    save_raw(raw_data)
