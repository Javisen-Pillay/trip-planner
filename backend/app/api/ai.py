import logging

from fastapi import APIRouter, HTTPException
from groq import APIError, RateLimitError
from langchain_core.exceptions import OutputParserException
from pydantic import ValidationError
from sqlalchemy.exc import SQLAlchemyError

from app.ai.workflow import run_travel_workflow
from app.api.trips import TripServiceDependency
from app.schemas.ai import AITripResponse
from app.schemas.trip import TripRequest
from app.services.demo_service import demo_limiter

router = APIRouter(
    prefix="/ai",
    tags=["Artificial Intelligence"],
)

logger = logging.getLogger(__name__)


def generate_itinerary_response(
    trip: TripRequest,
) -> AITripResponse:
    duration = (trip.endDate - trip.startDate).days + 1

    if duration > 7:
        raise HTTPException(
            status_code=422,
            detail="AI itineraries are limited to 7 days.",
        )

    if not demo_limiter.acquire():
        raise HTTPException(
            status_code=429,
            detail=(
                "Live AI generation is temporarily limited. "
                "Please try again later or view the sample itinerary."
            ),
        )

    try:
        result = run_travel_workflow(trip)

        return AITripResponse(
            status="success",
            itinerary=result["itinerary"],
            warnings=result["warnings"],
            completed_agents=result["completed_agents"],
            travel_data=result.get("travel_data", {}),
            retrieved_documents=result.get("retrieved_documents", []),
            budget_analysis=result.get("budget_analysis", {}),
        )

    except RateLimitError:
        raise HTTPException(
            status_code=429,
            detail="AI usage limit reached. Please try again later.",
        ) from None

    except (
        APIError,
        OutputParserException,
        ValidationError,
        RuntimeError,
    ) as exc:
        logger.error(
            "AI generation failed: %s (code=%s)",
            type(exc).__name__,
            getattr(exc, "code", None),
        )

        raise HTTPException(
            status_code=503,
            detail="Unable to generate itinerary. Please try again.",
        ) from None

    finally:
        demo_limiter.release()


@router.post(
    "/demo",
    response_model=AITripResponse,
)
def generate_demo_trip(
    trip: TripRequest,
):
    return generate_itinerary_response(trip)


@router.post(
    "/generate",
    response_model=AITripResponse,
)
def generate_ai_trip(
    trip: TripRequest,
    service: TripServiceDependency,
):
    response = generate_itinerary_response(trip)

    try:
        response.trip_id = service.save_ai_trip(
            request=trip,
            result=response,
        )

    except SQLAlchemyError as exc:
        logger.error(
            "AI itinerary storage failed: %s",
            type(exc).__name__,
        )

        raise HTTPException(
            status_code=503,
            detail="Unable to save generated itinerary.",
        ) from None

    return response
