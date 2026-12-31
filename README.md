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
    cd task2_api_fetch
    python3 main.py

## Features
- Accepts a city name from the user
- Converts city to lat/lon via Open-Meteo geocoding
- Displays temperature, wind speed, wind direction, timestamp
- Handles unknown cities, empty input, and network errors
- Logs every session to sample_output.txt
## Sample output
    --- Weather for Lagos, Nigeria ---
    Coordinates      : 6.4541, 3.3947
    Temperature      : 28.4 °C
    Wind speed       : 12.6 km/h
    Wind direction   : 210°
    Observed at      : 2026-12-30T12:15

## Test cases
- Valid city (Lagos, London) → weather shown
- Unknown city (Atlantis) → "No city found" error
- Empty input → "City name cannot be empty"
- Network failure → "Network/API error" message