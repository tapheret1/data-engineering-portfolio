# ETL Pipeline - Weather Data

## Overview

An ETL pipeline that extracts weather forecast data from the Open-Meteo API, transforms it into a clean tabular format, and loads it into a PostgreSQL data warehouse.

## Pipeline Steps

1. **Extract** (`extract.py`): Fetches 7-day weather forecasts for Vietnamese cities from the Open-Meteo API
2. **Transform** (`transform.py`): Flattens nested JSON, calculates derived metrics, handles data types
3. **Load** (`load.py`): Loads data into PostgreSQL with star schema (fact + dimension tables)

## Data Flow

```
Open-Meteo API → raw JSON → pandas DataFrame → PostgreSQL
```

## Usage

```bash
python extract.py   # Fetch raw data
python transform.py # Clean and structure
python load.py      # Load into warehouse
```
