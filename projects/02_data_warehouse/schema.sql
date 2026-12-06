-- Star Schema for Weather Data Warehouse

-- Dimension: Location
CREATE TABLE IF NOT EXISTS dim_location (
    location_id SERIAL PRIMARY KEY,
    city VARCHAR(100) NOT NULL UNIQUE
);

-- Dimension: Date
CREATE TABLE IF NOT EXISTS dim_date (
    date DATE PRIMARY KEY,
    year INTEGER NOT NULL,
    month INTEGER NOT NULL,
    day INTEGER NOT NULL,
    day_of_week VARCHAR(10) NOT NULL,
    quarter INTEGER NOT NULL
);

-- Fact: Weather Measurements
CREATE TABLE IF NOT EXISTS fact_weather (
    id SERIAL PRIMARY KEY,
    city VARCHAR(100) NOT NULL,
    date DATE NOT NULL,
    temp_max_c NUMERIC(5,2),
    temp_min_c NUMERIC(5,2),
    temp_avg_c NUMERIC(5,2),
    precipitation_mm NUMERIC(6,2),
    wind_speed_max_kmh NUMERIC(5,2),
    humidity_mean_pct NUMERIC(5,2),
    CONSTRAINT fk_date FOREIGN KEY (date) REFERENCES dim_date(date)
);

CREATE INDEX idx_fact_weather_date ON fact_weather(date);
CREATE INDEX idx_fact_weather_city ON fact_weather(city);
