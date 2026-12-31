# fetch_data_from_api

# Task 2: Fetch Data from an API and Display It

## Objective
Fetch live weather data from a public API and display it in a
user-friendly format for a city entered by the user.

## API used
Open-Meteo (https://open-meteo.com) — free, no API key required.
- Geocoding API: city name → coordinates
- Forecast API: coordinates → current weather

## How to run
    pip install requests
    python3 main.py

## Features
- Accepts a city name from the user
- Converts city to lat/lon via Open-Meteo geocoding
- Displays temperature, wind speed, wind direction, timestamp
- Handles unknown cities, empty input, and network errors
- Logs every session to sample_output.txt