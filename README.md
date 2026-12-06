# Data Engineering Portfolio

![CI](https://github.com/tapheret1/data-engineering-portfolio/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![License](https://img.shields.io/badge/License-MIT-green)

End-to-end data engineering projects demonstrating ETL pipelines, data warehouse design, and workflow orchestration.

## Architecture

```
┌─────────────┐     ┌──────────────┐     ┌──────────────┐     ┌────────────────┐
│  Weather API │────▶│   Extract    │────▶│  Transform   │────▶│  PostgreSQL    │
│  (OpenMeteo) │     │  (Python)    │     │  (pandas)    │     │  Data Warehouse│
└─────────────┘     └──────────────┘     └──────────────┘     └────────────────┘
                                │                                       │
                                └───────────── Airflow DAG ─────────────┘
```

## Projects

| # | Project | Description | Skills |
|---|---------|-------------|--------|
| 1 | [ETL Pipeline](projects/01_etl_pipeline/) | Extract weather data from API, transform, load into Postgres | Python, pandas, REST API, PostgreSQL |
| 2 | [Data Warehouse](projects/02_data_warehouse/) | Star schema design with analytical queries | SQL, Data Modeling, Dimensional Design |
| 3 | [Airflow DAG](projects/03_airflow_dag/) | Orchestrate ETL with scheduling, retries, and alerts | Apache Airflow, DAG Design |

## Tech Stack

- **Language:** Python 3.10+
- **Data Processing:** pandas
- **Database:** PostgreSQL 15
- **Orchestration:** Apache Airflow 2.x
- **Containerization:** Docker & Docker Compose
- **CI/CD:** GitHub Actions

## Quick Start

```bash
# Clone the repo
git clone https://github.com/tapheret1/data-engineering-portfolio.git
cd data-engineering-portfolio

# Start services
docker-compose up -d

# Install dependencies
pip install -r requirements.txt

# Run ETL pipeline
python projects/01_etl_pipeline/extract.py
python projects/01_etl_pipeline/transform.py
python projects/01_etl_pipeline/load.py

# Run tests
pytest tests/
```

## Project Details

### 1. ETL Pipeline

Fetches weather data from the [Open-Meteo API](https://open-meteo.com/) (free, no API key required), cleans and transforms the data using pandas, and loads it into a PostgreSQL data warehouse.

### 2. Data Warehouse

Star schema design with:
- **Fact table:** `fact_weather` (temperature, humidity, wind speed, precipitation)
- **Dimension tables:** `dim_location`, `dim_date`

Includes analytical queries for weather trend analysis.

### 3. Airflow DAG

Orchestrates the full ETL pipeline with:
- Daily scheduling
- Retry logic with exponential backoff
- Task dependencies
- Email alerting on failure

## License

MIT
