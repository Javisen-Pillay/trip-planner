import logging

import httpx

logger = logging.getLogger(__name__)

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"


def geocode_city(city: str) -> dict | None:
    parts = city.split(",", 1)

    city_name = parts[0].strip()

    country_hint = parts[1].strip().casefold() if len(parts) > 1 else None

    if not city_name:
        return None

    try:
        response = httpx.get(
            GEOCODING_URL,
            params={
                "name": city_name,
                "count": 10,
                "language": "en",
                "format": "json",
            },
            timeout=10.0,
        )

        response.raise_for_status()

        results = response.json().get("results", [])

        if not results:
            return None

        if country_hint:
            matches = [
                item
                for item in results
                if country_hint
                in {
                    item.get("country", "").casefold(),
                    item.get("country_code", "").casefold(),
                    item.get("admin1", "").casefold(),
                }
            ]

            if not matches:
                return None

            location = matches[0]
        else:
            location = results[0]

        return {
            "name": location["name"],
            "country": location.get("country", ""),
            "latitude": location["latitude"],
            "longitude": location["longitude"],
            "timezone": location.get("timezone", "UTC"),
        }

    except (httpx.HTTPError, ValueError, KeyError) as exc:
        logger.warning(
            "Geocoding unavailable: %s",
            type(exc).__name__,
        )

        return None
