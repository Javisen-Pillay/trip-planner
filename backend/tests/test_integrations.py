from datetime import date, timedelta
from unittest.mock import patch

import httpx

from app.integrations.geocoding import geocode_city
from app.integrations.weather import get_weather
from app.integrations.wikipedia import get_destination_info


def test_geocode_city_success():

    with patch("app.integrations.geocoding.httpx.get") as mock_get:
        mock_get.return_value.json.return_value = {
            "results": [
                {
                    "name": "Paris",
                    "country": "France",
                    "latitude": 48.8566,
                    "longitude": 2.3522,
                    "timezone": "Europe/Paris",
                }
            ]
        }

        result = geocode_city("Paris, France")

        assert result is not None
        assert result["name"] == "Paris"
        assert result["country"] == "France"


def test_geocode_city_not_found():

    with patch("app.integrations.geocoding.httpx.get") as mock_get:
        mock_get.return_value.json.return_value = {"results": []}

        assert geocode_city("invalidcity") is None


def test_geocode_city_api_failure():

    with patch("app.integrations.geocoding.httpx.get") as mock_get:
        mock_get.side_effect = httpx.ConnectError("Connection failed")

        assert geocode_city("Paris") is None


def test_geocode_country_mismatch():

    with patch("app.integrations.geocoding.httpx.get") as mock_get:
        mock_get.return_value.json.return_value = {
            "results": [
                {
                    "name": "Paris",
                    "country": "United States",
                }
            ]
        }

        assert geocode_city("Paris, France") is None


def test_weather_future_date():

    with patch("app.integrations.weather.httpx.get") as mock_get:
        result = get_weather(
            latitude=48.8566,
            longitude=2.3522,
            start_date=date.today() + timedelta(days=90),
            end_date=date.today() + timedelta(days=92),
        )

        assert result["available"] is False

        mock_get.assert_not_called()


def test_weather_success():

    today = date.today()

    with patch("app.integrations.weather.httpx.get") as mock_get:
        mock_get.return_value.json.return_value = {
            "daily": {
                "time": [today.isoformat()],
                "temperature_2m_max": [15],
                "temperature_2m_min": [8],
                "precipitation_probability_max": [20],
                "weather_code": [0],
            }
        }

        result = get_weather(
            latitude=48.8566,
            longitude=2.3522,
            start_date=today,
            end_date=today,
        )

        assert result["available"] is True
        assert len(result["forecast"]) == 1
        assert result["forecast"][0]["conditions"] == "Clear sky"


def test_weather_api_failure():

    today = date.today()

    with patch("app.integrations.weather.httpx.get") as mock_get:
        mock_get.side_effect = httpx.ConnectError("Connection failed")

        result = get_weather(
            latitude=48.8566,
            longitude=2.3522,
            start_date=today,
            end_date=today,
        )

        assert result["available"] is False


def test_wikipedia_success():

    with patch("app.integrations.wikipedia.httpx.get") as mock_get:
        mock_get.return_value.json.return_value = {
            "query": {
                "pages": [
                    {
                        "title": "Paris",
                        "extract": "Example city information.",
                        "fullurl": ("https://en.wikipedia.org/wiki/Paris"),
                    }
                ]
            }
        }

        result = get_destination_info("Paris")

        assert result is not None
        assert result["title"] == "Paris"
        assert result["source"] == "Wikipedia"


def test_wikipedia_api_failure():

    with patch("app.integrations.wikipedia.httpx.get") as mock_get:
        mock_get.side_effect = httpx.ConnectError("Connection failed")

        assert get_destination_info("Paris") is None
