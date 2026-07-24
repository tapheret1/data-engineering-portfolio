"""Load cleaned weather data into PostgreSQL data warehouse."""

from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine

CLEAN_DIR = Path(__file__).parent / "data" / "clean"

DB_URL = "postgresql://de_user:de_password@localhost:5432/weather_dw"


def get_engine():
    return create_engine(DB_URL)


def load_dimensions(df: pd.DataFrame, engine) -> None:
    """Load dimension tables."""
    dim_location = df[["city"]].drop_duplicates().reset_index(drop=True)
    dim_location.index += 1
    dim_location.index.name = "location_id"
    dim_location.to_sql("dim_location", engine, if_exists="replace")

    dim_date = pd.DataFrame({"date": df["date"].unique()})
    dim_date["year"] = dim_date["date"].dt.year
    dim_date["month"] = dim_date["date"].dt.month
    dim_date["day"] = dim_date["date"].dt.day
    dim_date["day_of_week"] = dim_date["date"].dt.day_name()
    dim_date["quarter"] = dim_date["date"].dt.quarter
    dim_date.to_sql("dim_date", engine, if_exists="replace", index=False)


def load_facts(df: pd.DataFrame, engine) -> None:
    """Load fact table."""
    df.to_sql("fact_weather", engine, if_exists="replace", index=False)


def main():
    df = pd.read_csv(CLEAN_DIR / "weather_clean.csv", parse_dates=["date"])
    engine = get_engine()
    load_dimensions(df, engine)
    load_facts(df, engine)
    print(f"Loaded {len(df)} records into data warehouse")


if __name__ == "__main__":
    main()
