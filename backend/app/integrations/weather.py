import logging
from datetime import date, timedelta

import httpx

logger = logging.getLogger(__name__)

WEATHER_URL = "https://api.open-meteo.com/v1/forecast"

WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Freezing fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Heavy drizzle",
    61: "Light rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Light snow",
    73: "Moderate snow",
    75: "Heavy snow",
    80: "Light rain showers",
    81: "Moderate rain showers",
    82: "Heavy rain showers",
    95: "Thunderstorm",
    96: "Thunderstorm with hail",
    99: "Thunderstorm with heavy hail",
}


def get_weather(
    latitude: float,
    longitude: float,
    start_date: date,
    end_date: date,
) -> dict:

    today = date.today()

    forecast_limit = today + timedelta(days=15)

    if start_date < today or end_date > forecast_limit:
        return {
            "available": False,
            "message": (
                "A forecast for the complete travel period is not available yet."
            ),
        }

    try:
        response = httpx.get(
            WEATHER_URL,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "daily": (
                    "temperature_2m_max,"
                    "temperature_2m_min,"
                    "precipitation_probability_max,"
                    "weather_code"
                ),
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat(),
                "timezone": "auto",
            },
            timeout=10.0,
        )

        response.raise_for_status()

        daily = response.json()["daily"]

        forecast = []

        for index, day in enumerate(daily["time"]):
            code = daily["weather_code"][index]

            forecast.append(
                {
                    "date": day,
                    "max_temperature": daily["temperature_2m_max"][index],
                    "min_temperature": daily["temperature_2m_min"][index],
                    "rain_probability": daily["precipitation_probability_max"][index],
                    "conditions": WEATHER_CODES.get(
                        code,
                        "Unknown",
                    ),
                }
            )

        return {
            "available": True,
            "forecast": forecast,
            "temperature_unit": "Celsius",
            "source": "Open-Meteo",
        }

    except (
        httpx.HTTPError,
        ValueError,
        KeyError,
        IndexError,
        TypeError,
    ) as exc:
        logger.warning(
            "Weather unavailable: %s",
            type(exc).__name__,
        )

        return {
            "available": False,
            "message": "Weather data is unavailable.",
        }
