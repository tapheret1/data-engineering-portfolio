-- Seed data for development and testing

INSERT INTO dim_location (city) VALUES
    ('Ho Chi Minh City'),
    ('Hanoi'),
    ('Da Nang')
ON CONFLICT (city) DO NOTHING;

INSERT INTO dim_date (date, year, month, day, day_of_week, quarter) VALUES
    ('2026-05-01', 2026, 5, 1, 'Friday', 2),
    ('2026-05-02', 2026, 5, 2, 'Saturday', 2),
    ('2026-05-03', 2026, 5, 3, 'Sunday', 2),
    ('2026-05-04', 2026, 5, 4, 'Monday', 2),
    ('2026-05-05', 2026, 5, 5, 'Tuesday', 2),
    ('2026-05-06', 2026, 5, 6, 'Wednesday', 2),
    ('2026-05-07', 2026, 5, 7, 'Thursday', 2)
ON CONFLICT (date) DO NOTHING;

INSERT INTO fact_weather (city, date, temp_max_c, temp_min_c, temp_avg_c, precipitation_mm, wind_speed_max_kmh, humidity_mean_pct) VALUES
    ('Ho Chi Minh City', '2026-05-01', 34.5, 25.2, 29.85, 2.1, 15.3, 72.0),
    ('Ho Chi Minh City', '2026-05-02', 33.8, 24.9, 29.35, 5.4, 12.7, 78.0),
    ('Ho Chi Minh City', '2026-05-03', 35.1, 26.0, 30.55, 0.0, 10.2, 68.0),
    ('Hanoi', '2026-05-01', 31.2, 22.5, 26.85, 8.3, 18.1, 80.0),
    ('Hanoi', '2026-05-02', 29.8, 21.3, 25.55, 15.2, 22.4, 85.0),
    ('Hanoi', '2026-05-03', 32.0, 23.1, 27.55, 1.0, 14.6, 75.0),
    ('Da Nang', '2026-05-01', 33.0, 24.0, 28.50, 0.5, 16.8, 70.0),
    ('Da Nang', '2026-05-02', 32.5, 23.8, 28.15, 3.2, 19.5, 74.0),
    ('Da Nang', '2026-05-03', 34.2, 25.1, 29.65, 0.0, 11.3, 66.0);
