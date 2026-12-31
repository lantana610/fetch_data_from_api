import requests


GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
TIMEOUT = 10

def get_coordinates(city):
    """Return (name, country, latitude, longitude) for a city name.

    Raises ValueError if the city is not found.
    Raises requests.RequestException on network/HTTP problems.
    """
    params = {"name": city, "count": 1, "language": "en", "format": "json"}
    response = requests.get(GEOCODE_URL, params=params, timeout=TIMEOUT)
    response.raise_for_status()
    data = response.json()

    results = data.get("results")
    if not results:
        raise ValueError(f"No city found matching '{city}'.")

    place = results[0]
    return (
        place["name"],
        place.get("country", "Unknown"),
        place["latitude"],
        place["longitude"],
    )

def get_weather(latitude, longitude):
    """Return the 'current_weather' dict for the given coordinates."""
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current_weather": "true",
    }
    response = requests.get(FORECAST_URL, params=params, timeout=TIMEOUT)
    response.raise_for_status()
    data = response.json()
    
    current = data.get("current_weather")
    if not current:
        raise ValueError("Weather data not available for these coordinates.")
    return current
