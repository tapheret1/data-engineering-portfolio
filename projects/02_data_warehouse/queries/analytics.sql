-- Average temperature by city (last 7 days)
SELECT
    city,
    ROUND(AVG(temp_avg_c), 2) AS avg_temperature,
    ROUND(AVG(humidity_mean_pct), 2) AS avg_humidity
FROM fact_weather
WHERE date >= CURRENT_DATE - INTERVAL '7 days'
GROUP BY city
ORDER BY avg_temperature DESC;

-- Daily precipitation trend
SELECT
    d.date,
    d.day_of_week,
    SUM(f.precipitation_mm) AS total_precipitation
FROM fact_weather f
JOIN dim_date d ON f.date = d.date
GROUP BY d.date, d.day_of_week
ORDER BY d.date;

-- Hottest days per city
SELECT
    city,
    date,
    temp_max_c
FROM (
    SELECT
        city,
        date,
        temp_max_c,
        ROW_NUMBER() OVER (PARTITION BY city ORDER BY temp_max_c DESC) AS rn
    FROM fact_weather
) ranked
WHERE rn <= 3
ORDER BY city, temp_max_c DESC;

-- Weather summary statistics
SELECT
    city,
    COUNT(*) AS total_records,
    ROUND(MIN(temp_min_c), 2) AS coldest,
    ROUND(MAX(temp_max_c), 2) AS hottest,
    ROUND(SUM(precipitation_mm), 2) AS total_rain_mm,
    ROUND(AVG(wind_speed_max_kmh), 2) AS avg_wind
FROM fact_weather
GROUP BY city;
