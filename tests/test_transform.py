"""Tests for the transform module."""

from importlib import import_module

import pandas as pd

transform = import_module('projects.01_etl_pipeline.transform').transform


SAMPLE_RAW = [
    {
        "city": "Ho Chi Minh City",
        "daily": {
            "time": ["2026-05-01", "2026-05-02"],
            "temperature_2m_max": [34.5, 33.8],
            "temperature_2m_min": [25.2, 24.9],
            "precipitation_sum": [2.1, 5.4],
            "windspeed_10m_max": [15.3, 12.7],
            "relative_humidity_2m_mean": [72.0, 78.0],
        },
    }
]


def test_transform_returns_dataframe():
    df = transform(SAMPLE_RAW)
    assert isinstance(df, pd.DataFrame)


def test_transform_row_count():
    df = transform(SAMPLE_RAW)
    assert len(df) == 2


def test_transform_columns():
    df = transform(SAMPLE_RAW)
    expected = {"city", "date", "temp_max_c", "temp_min_c", "temp_avg_c",
                "precipitation_mm", "wind_speed_max_kmh", "humidity_mean_pct"}
    assert expected == set(df.columns)


def test_transform_avg_calculation():
    df = transform(SAMPLE_RAW)
    row = df.iloc[0]
    expected_avg = round((34.5 + 25.2) / 2, 2)
    assert row["temp_avg_c"] == expected_avg


def test_transform_date_type():
    df = transform(SAMPLE_RAW)
    assert pd.api.types.is_datetime64_any_dtype(df["date"])
