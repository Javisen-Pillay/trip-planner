from typing import Annotated

from fastapi import APIRouter, Depends, Query, Response
from sqlalchemy.orm import Session

from app.api.auth import CurrentUserDependency
from app.db.session import get_db
from app.repositories.trip_repository import TripRepository
from app.schemas.trip import (
    SavedTripResponse,
    TripRequest,
    TripResponse,
)
from app.services.trip_service import TripService

router = APIRouter(
    prefix="/trips",
    tags=["Trips"],
)


def get_trip_service(
    db: Annotated[Session, Depends(get_db)],
    user: CurrentUserDependency,
) -> TripService:
    repository = TripRepository(db)

    return TripService(
        repository=repository,
        user_id=user.id,
    )


TripServiceDependency = Annotated[
    TripService,
    Depends(get_trip_service),
]


@router.post("/generate", response_model=TripResponse)
def generate_trip(
    request: TripRequest,
    service: TripServiceDependency,
):
    return service.generate_trip(request)


@router.get("", response_model=list[SavedTripResponse])
def get_trips(
    service: TripServiceDependency,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
):
    return service.get_all_trips(skip, limit)


@router.get("/{trip_id}", response_model=SavedTripResponse)
def get_trip(
    trip_id: int,
    service: TripServiceDependency,
):
    return service.get_trip(trip_id)


@router.put("/{trip_id}", response_model=SavedTripResponse)
def update_trip(
    trip_id: int,
    request: TripRequest,
    service: TripServiceDependency,
):
    return service.update_trip(trip_id, request)


@router.delete("/{trip_id}", status_code=204)
def delete_trip(
    trip_id: int,
    service: TripServiceDependency,
):
    service.delete_trip(trip_id)

    return Response(status_code=204)
