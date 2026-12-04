from fastapi import HTTPException

from app.models.trip import Trip
from app.repositories.trip_repository import TripRepository
from app.schemas.ai import AITripResponse
from app.schemas.trip import (
    SavedTripResponse,
    TripRequest,
    TripResponse,
)


class TripService:
    def __init__(
        self,
        repository: TripRepository,
        user_id: int,
    ):
        self.repository = repository
        self.user_id = user_id

    def generate_trip(self, request: TripRequest) -> TripResponse:
        trip = Trip(
            user_id=self.user_id,
            destination=request.destination,
            departure_city=request.departureCity,
            start_date=request.startDate,
            end_date=request.endDate,
            budget=request.budget,
            travelers=request.travelers,
            interests=request.interests,
            status="pending",
        )

        saved_trip = self.repository.create(trip)

        duration = (saved_trip.end_date - saved_trip.start_date).days + 1

        daily_budget = round(saved_trip.budget / duration, 2)

        return TripResponse(
            id=saved_trip.id,
            status="success",
            destination=saved_trip.destination,
            departureCity=saved_trip.departure_city,
            duration=duration,
            totalBudget=float(saved_trip.budget),
            dailyBudget=float(daily_budget),
            travelers=saved_trip.travelers,
            interests=saved_trip.interests,
            message="Travel request saved successfully.",
        )

    def save_ai_trip(
        self,
        request: TripRequest,
        result: AITripResponse,
    ) -> int:
        trip = Trip(
            user_id=self.user_id,
            destination=request.destination,
            departure_city=request.departureCity,
            start_date=request.startDate,
            end_date=request.endDate,
            budget=request.budget,
            travelers=request.travelers,
            interests=request.interests,
            status="completed",
            itinerary_data=result.model_dump(
                mode="json",
                exclude={"trip_id"},
            ),
        )

        saved_trip = self.repository.create(trip)

        return saved_trip.id

    def get_all_trips(
        self,
        skip: int = 0,
        limit: int = 100,
    ) -> list[SavedTripResponse]:
        trips = self.repository.get_all(
            user_id=self.user_id,
            skip=skip,
            limit=limit,
        )

        return [self._to_response(trip) for trip in trips]

    def get_trip(self, trip_id: int) -> SavedTripResponse:
        trip = self._get_or_raise(trip_id)

        return self._to_response(trip)

    def update_trip(
        self,
        trip_id: int,
        request: TripRequest,
    ) -> SavedTripResponse:
        trip = self._get_or_raise(trip_id)

        trip.destination = request.destination
        trip.departure_city = request.departureCity
        trip.start_date = request.startDate
        trip.end_date = request.endDate
        trip.budget = request.budget
        trip.travelers = request.travelers
        trip.interests = request.interests
        trip.status = "pending"
        trip.itinerary_data = None

        updated_trip = self.repository.update(trip)

        return self._to_response(updated_trip)

    def delete_trip(self, trip_id: int) -> None:
        trip = self._get_or_raise(trip_id)

        self.repository.delete(trip)

    def _get_or_raise(self, trip_id: int) -> Trip:
        trip = self.repository.get_by_id(
            trip_id=trip_id,
            user_id=self.user_id,
        )

        if trip is None:
            raise HTTPException(
                status_code=404,
                detail="Trip not found",
            )

        return trip

    @staticmethod
    @staticmethod
    def _to_response(trip: Trip) -> SavedTripResponse:
        itinerary_data = None

        if trip.itinerary_data is not None:
            itinerary_data = AITripResponse.model_validate(trip.itinerary_data)
            itinerary_data.trip_id = trip.id

        return SavedTripResponse(
            id=trip.id,
            destination=trip.destination,
            departureCity=trip.departure_city,
            startDate=trip.start_date,
            endDate=trip.end_date,
            budget=float(trip.budget),
            travelers=trip.travelers,
            interests=trip.interests,
            status=trip.status,
            createdAt=trip.created_at,
            itineraryData=itinerary_data,
        )
