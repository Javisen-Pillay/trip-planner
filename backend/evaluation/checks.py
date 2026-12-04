import math

from app.schemas.itinerary import Itinerary
from app.schemas.trip import TripRequest


def evaluate_itinerary(
    trip: TripRequest,
    itinerary: Itinerary,
    warnings: list[str] | None = None,
) -> dict:

    warnings = warnings or []

    expected_duration = (trip.endDate - trip.startDate).days + 1

    activity_cost = sum(
        activity.estimated_cost for day in itinerary.days for activity in day.activities
    )

    expected_total = (
        itinerary.accommodation_estimate
        + itinerary.transportation_estimate
        + itinerary.food_estimate
        + activity_cost
    )

    within_budget = itinerary.total_estimated_cost <= float(trip.budget)

    budget_warning = any("budget" in warning.lower() for warning in warnings)

    checks = {
        "correct_destination": (
            itinerary.destination.strip().casefold()
            == trip.destination.strip().casefold()
        ),
        "correct_duration": (itinerary.duration == expected_duration),
        "correct_number_of_days": (len(itinerary.days) == expected_duration),
        "chronological_days": (
            [day.day for day in itinerary.days] == list(range(1, expected_duration + 1))
        ),
        "correct_currency": (itinerary.currency == "CAD"),
        "two_activities_per_day": all(
            len(day.activities) == 2 for day in itinerary.days
        ),
        "correct_daily_costs": all(
            math.isclose(
                day.estimated_cost,
                sum(activity.estimated_cost for activity in day.activities),
                abs_tol=0.01,
            )
            for day in itinerary.days
        ),
        "correct_total_cost": math.isclose(
            itinerary.total_estimated_cost,
            expected_total,
            abs_tol=0.01,
        ),
        "budget_handled": (within_budget or budget_warning),
    }

    passed = sum(checks.values())

    return {
        "checks": checks,
        "passed": passed,
        "total": len(checks),
        "score": round(passed / len(checks), 4),
        "within_budget": within_budget,
    }
