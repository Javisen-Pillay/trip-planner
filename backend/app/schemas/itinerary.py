from pydantic import BaseModel, Field


class Activity(BaseModel):
    name: str
    description: str
    location: str
    time: str
    estimated_cost: float = Field(ge=0)


class DayPlan(BaseModel):
    day: int = Field(ge=1)
    title: str
    activities: list[Activity]
    estimated_cost: float = Field(ge=0)


class Itinerary(BaseModel):
    destination: str
    summary: str
    duration: int = Field(ge=1)
    currency: str = "CAD"
    days: list[DayPlan]
    accommodation_estimate: float = Field(ge=0)
    transportation_estimate: float = Field(ge=0)
    food_estimate: float = Field(ge=0)
    total_estimated_cost: float = Field(ge=0)
    travel_tips: list[str]
