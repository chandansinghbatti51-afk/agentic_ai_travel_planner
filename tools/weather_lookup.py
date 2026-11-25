
import httpx

GEOCODING_URL = (
    "https://geocoding-api.open-meteo.com/v1/search"
)

FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

def get_city_coordinates(city):
    """
    Convert a city name into latitude and longitude.
    """

    if not city or not city.strip():
        raise ValueError("City name cannot be empty.")

    params = {
        "name": city.strip(),
        "count": 1,
        "language": "en",
        "format": "json"
    }

    try:
        response = httpx.get(
            GEOCODING_URL,
            params=params,
            timeout=10.0
        )

        response.raise_for_status()

        data = response.json()

    except httpx.TimeoutException as exc:
        raise RuntimeError(
            "Geocoding API request timed out."
        ) from exc

    except httpx.HTTPStatusError as exc:
        raise RuntimeError(
            f"Geocoding API returned HTTP {exc.response.status_code}."
        ) from exc

    except httpx.RequestError as exc:
        raise RuntimeError(
            "Unable to connect to the Geocoding API."
        ) from exc

    results = data.get("results", [])

    if not results:
        raise ValueError(
            f"No location found for city: {city}"
        )

    location = results[0]

    return {
        "name": location["name"],
        "country": location.get("country"),
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        "timezone": location.get("timezone")
    }



def get_current_weather(latitude, longitude, timezone="auto"):
    """
    Retrieve current weather using geographical coordinates.
    """

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "precipitation",
            "weather_code",
            "wind_speed_10m"
        ],
        "timezone": timezone
    }

    try:
        response = httpx.get(
            FORECAST_URL,
            params=params,
            timeout=10.0
        )

        response.raise_for_status()

        data = response.json()

    except httpx.TimeoutException as exc:
        raise RuntimeError(
            "Weather API request timed out."
        ) from exc

    except httpx.HTTPStatusError as exc:
        raise RuntimeError(
            f"Weather API returned HTTP {exc.response.status_code}."
        ) from exc

    except httpx.RequestError as exc:
        raise RuntimeError(
            "Unable to connect to the Weather API."
        ) from exc

    current = data.get("current")

    if not current:
        raise RuntimeError(
            "Current weather data is unavailable."
        )

    return {
        "time": current.get("time"),
        "temperature": current.get("temperature_2m"),
        "humidity": current.get("relative_humidity_2m"),
        "feels_like": current.get("apparent_temperature"),
        "precipitation": current.get("precipitation"),
        "weather_code": current.get("weather_code"),
        "wind_speed": current.get("wind_speed_10m"),
        "timezone": data.get("timezone")
    }

def get_weather(city):
    """
    Get current weather for a city by combining
    geocoding and weather forecast APIs.
    """

    location = get_city_coordinates(city)

    weather = get_current_weather(
        location["latitude"],
        location["longitude"],
        location["timezone"] or "auto"
    )

    return {
        "city": location["name"],
        "country": location["country"],
        "latitude": location["latitude"],
        "longitude": location["longitude"],
        **weather
    }