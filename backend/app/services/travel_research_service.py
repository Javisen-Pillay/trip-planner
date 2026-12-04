from app.integrations.geocoding import geocode_city
from app.integrations.weather import get_weather
from app.integrations.wikipedia import get_destination_info
from app.schemas.trip import TripRequest


def collect_travel_data(trip: TripRequest) -> dict:

    location = geocode_city(trip.destination)

    destination_info = get_destination_info(trip.destination)

    weather = {
        "available": False,
        "message": "Destination coordinates unavailable.",
    }

    if location:
        weather = get_weather(
            latitude=location["latitude"],
            longitude=location["longitude"],
            start_date=trip.startDate,
            end_date=trip.endDate,
        )

    return {
        "destination": trip.destination,
        "location": location,
        "destination_info": destination_info,
        "weather": weather,
    }
