from datetime import date, timedelta

import pytest

from app.schemas.itinerary import Itinerary
from app.schemas.trip import TripRequest
from evaluation.checks import evaluate_itinerary


@pytest.fixture
def sample_trip():
    travel_date = date.today() + timedelta(days=30)

    return TripRequest(
        destination="Paris, France",
        departureCity="Ottawa, Canada",
        startDate=travel_date,
        endDate=travel_date,
        budget=2000,
        travelers=1,
        interests=["Culture"],
    )


@pytest.fixture
def sample_itinerary():
    return Itinerary(
        destination="Paris, France",
        summary="A cultural trip to Paris.",
        duration=1,
        currency="CAD",
        days=[
            {
                "day": 1,
                "title": "Explore Paris",
                "activities": [
                    {
                        "name": "Museum visit",
                        "description": "Explore art.",
                        "location": "Paris",
                        "time": "10:00",
                        "estimated_cost": 30,
                    },
                    {
                        "name": "Historic walk",
                        "description": "Explore the city.",
                        "location": "Paris",
                        "time": "14:00",
                        "estimated_cost": 20,
                    },
                ],
                "estimated_cost": 50,
            },
        ],
        accommodation_estimate=150,
        transportation_estimate=1000,
        food_estimate=50,
        total_estimated_cost=1250,
        travel_tips=["Verify opening hours."],
    )


def test_valid_itinerary(
    sample_trip,
    sample_itinerary,
):
    result = evaluate_itinerary(
        sample_trip,
        sample_itinerary,
    )

    assert result["score"] == 1.0
    assert result["passed"] == 9


def test_incorrect_destination(
    sample_trip,
    sample_itinerary,
):
    sample_itinerary.destination = "Tokyo, Japan"

    result = evaluate_itinerary(
        sample_trip,
        sample_itinerary,
    )

    assert not result["checks"]["correct_destination"]


def test_incorrect_duration(
    sample_trip,
    sample_itinerary,
):
    sample_itinerary.duration = 3

    result = evaluate_itinerary(
        sample_trip,
        sample_itinerary,
    )

    assert not result["checks"]["correct_duration"]


def test_incorrect_total(
    sample_trip,
    sample_itinerary,
):
    sample_itinerary.total_estimated_cost = 500

    result = evaluate_itinerary(
        sample_trip,
        sample_itinerary,
    )

    assert not result["checks"]["correct_total_cost"]


def test_over_budget_without_warning(
    sample_trip,
    sample_itinerary,
):
    sample_trip.budget = 500

    result = evaluate_itinerary(
        sample_trip,
        sample_itinerary,
    )

    assert not result["within_budget"]
    assert not result["checks"]["budget_handled"]


def test_over_budget_with_warning(
    sample_trip,
    sample_itinerary,
):
    sample_trip.budget = 500

    result = evaluate_itinerary(
        sample_trip,
        sample_itinerary,
        warnings=["Estimated costs exceed the budget."],
    )

    assert not result["within_budget"]
    assert result["checks"]["budget_handled"]
