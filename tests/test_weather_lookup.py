import pytest
import httpx
from unittest.mock import patch
from tools.weather_lookup import get_weather
from tools.weather_lookup import get_current_weather
from tools.weather_lookup import get_city_coordinates


@patch("tools.weather_lookup.httpx.get")
def test_get_city_coordinates_success(mock_get):

    mock_get.return_value.json.return_value = {
        "results": [
            {
                "name": "Hyderabad",
                "country": "India",
                "latitude": 17.38405,
                "longitude": 78.45636,
                "timezone": "Asia/Kolkata"
            }
        ]
    }

    result = get_city_coordinates("Hyderabad")

    assert result["name"] == "Hyderabad"
    assert result["country"] == "India"
    assert result["latitude"] == 17.38405
    assert result["longitude"] == 78.45636
    assert result["timezone"] == "Asia/Kolkata"

    mock_get.assert_called_once()


def test_get_city_coordinates_invalid_city():
    with patch("tools.weather_lookup.httpx.get") as mock_get:

        mock_get.return_value.json.return_value = {
            "results": []
        }

        with pytest.raises(
            ValueError,
            match="No location found"
        ):
            get_city_coordinates("InvalidCityXYZ123")


def test_get_city_coordinates_empty_city():

    with pytest.raises(
        ValueError,
        match="City name cannot be empty"
    ):
        get_city_coordinates("")
@patch("tools.weather_lookup.httpx.get")
def test_get_current_weather_success(mock_get):

    mock_get.return_value.json.return_value = {
        "current": {
            "time": "2026-11-25T18:00",
            "temperature_2m": 24.4,
            "relative_humidity_2m": 80,
            "apparent_temperature": 27.3,
            "precipitation": 0.2,
            "weather_code": 53,
            "wind_speed_10m": 8.7
        },
        "timezone": "Asia/Kolkata"
    }

    result = get_current_weather(
        17.38405,
        78.45636,
        "Asia/Kolkata"
    )

    assert result["temperature"] == 24.4
    assert result["humidity"] == 80
    assert result["feels_like"] == 27.3
    assert result["precipitation"] == 0.2
    assert result["weather_code"] == 53
    assert result["wind_speed"] == 8.7
    assert result["timezone"] == "Asia/Kolkata"

    mock_get.assert_called_once()




@patch(
    "tools.weather_lookup.httpx.get",
    side_effect=httpx.TimeoutException("Test timeout")
)
def test_get_current_weather_timeout(mock_get):

    with pytest.raises(
        RuntimeError,
        match="Weather API request timed out"
    ):
        get_current_weather(
            17.38405,
            78.45636,
            "Asia/Kolkata"
        )


@patch("tools.weather_lookup.httpx.get")
def test_get_current_weather_http_error(mock_get):

    mock_get.return_value = httpx.Response(
        500,
        request=httpx.Request(
            "GET",
            "https://api.open-meteo.com/v1/forecast"
        )
    )

    with pytest.raises(
        RuntimeError,
        match="Weather API returned HTTP 500"
    ):
        get_current_weather(
            17.38405,
            78.45636,
            "Asia/Kolkata"
        )

@patch("tools.weather_lookup.get_current_weather")
@patch("tools.weather_lookup.get_city_coordinates")
def test_get_weather_success(mock_coordinates, mock_weather):

    mock_coordinates.return_value = {
        "name": "Hyderabad",
        "country": "India",
        "latitude": 17.38405,
        "longitude": 78.45636,
        "timezone": "Asia/Kolkata"
    }

    mock_weather.return_value = {
        "temperature": 24.4,
        "humidity": 80,
        "feels_like": 27.3,
        "precipitation": 0.2,
        "weather_code": 53,
        "wind_speed": 8.7,
        "timezone": "Asia/Kolkata"
    }

    result = get_weather("Hyderabad")

    assert result["city"] == "Hyderabad"
    assert result["country"] == "India"
    assert result["temperature"] == 24.4
    assert result["humidity"] == 80

    mock_coordinates.assert_called_once_with("Hyderabad")

    mock_weather.assert_called_once_with(
        17.38405,
        78.45636,
        "Asia/Kolkata"
    )