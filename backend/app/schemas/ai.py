from pydantic import BaseModel, Field

from app.schemas.itinerary import Itinerary


class AITripResponse(BaseModel):
    status: str
    itinerary: Itinerary
    warnings: list[str]
    completed_agents: list[str]

    trip_id: int | None = None

    travel_data: dict = Field(default_factory=dict)

    retrieved_documents: list[dict] = Field(default_factory=list)

    budget_analysis: dict = Field(default_factory=dict)
