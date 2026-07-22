"""Transform raw weather data into clean, structured format."""

import json
from pathlib import Path

import pandas as pd

RAW_DIR = Path(__file__).parent / "data" / "raw"
CLEAN_DIR = Path(__file__).parent / "data" / "clean"


def load_raw() -> list[dict]:
    """Load raw JSON data."""
    with open(RAW_DIR / "weather_raw.json") as f:
        return json.load(f)


def transform(raw_data: list[dict]) -> pd.DataFrame:
    """Flatten and clean weather data into tabular format."""
    rows = []
    for city_data in raw_data:
        city = city_data["city"]
        daily = city_data["daily"]
        dates = daily["time"]

        for i, date in enumerate(dates):
            rows.append({
                "city": city,
                "date": date,
                "temp_max_c": daily["temperature_2m_max"][i],
                "temp_min_c": daily["temperature_2m_min"][i],
                "precipitation_mm": daily["precipitation_sum"][i],
                "wind_speed_max_kmh": daily["windspeed_10m_max"][i],
                "humidity_mean_pct": daily["relative_humidity_2m_mean"][i],
            })

    df = pd.DataFrame(rows)
    df["date"] = pd.to_datetime(df["date"])
    df["temp_avg_c"] = (df["temp_max_c"] + df["temp_min_c"]) / 2
    df = df.round(2)
    return df


def save_clean(df: pd.DataFrame) -> Path:
    """Save cleaned data to CSV."""
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)
    output_path = CLEAN_DIR / "weather_clean.csv"
    df.to_csv(output_path, index=False)
    print(f"Saved {len(df)} rows to {output_path}")
    return output_path


if __name__ == "__main__":
    raw = load_raw()
    df = transform(raw)
    save_clean(df)
    print(df.head(10))
