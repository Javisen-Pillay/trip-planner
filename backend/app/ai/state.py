from typing import TypedDict

from app.schemas.itinerary import Itinerary
from app.schemas.trip import TripRequest


class TravelState(TypedDict, total=False):
    trip: TripRequest
    research: str
    travel_data: dict
    retrieved_documents: list[dict]
    itinerary: Itinerary
    warnings: list[str]
    completed_agents: list[str]
    budget_analysis: dict
