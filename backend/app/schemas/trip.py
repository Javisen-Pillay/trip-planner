from datetime import date, datetime
from decimal import Decimal

from pydantic import BaseModel, Field, model_validator

from app.schemas.ai import AITripResponse


class TripRequest(BaseModel):
    destination: str = Field(min_length=2, max_length=100)
    departureCity: str = Field(min_length=2, max_length=100)
    startDate: date
    endDate: date
    budget: Decimal = Field(
        gt=0,
        le=1000000,
        decimal_places=2,
    )
    travelers: int = Field(ge=1, le=20)
    interests: list[str] = Field(
        default_factory=list,
        max_length=20,
    )

    @model_validator(mode="after")
    def validate_dates(self):
        if self.startDate < date.today():
            raise ValueError("Start date cannot be in the past")

        if self.endDate < self.startDate:
            raise ValueError("End date must be after or equal to start date")

        return self


class TripResponse(BaseModel):
    id: int
    status: str
    destination: str
    departureCity: str
    duration: int
    totalBudget: float
    dailyBudget: float
    travelers: int
    interests: list[str]
    message: str


class SavedTripResponse(BaseModel):
    id: int
    destination: str
    departureCity: str
    startDate: date
    endDate: date
    budget: float
    travelers: int
    interests: list[str]
    status: str
    createdAt: datetime

    itineraryData: AITripResponse | None = None
