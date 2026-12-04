from app.ai.state import TravelState


def validation_agent(state: TravelState) -> dict:
    trip = state["trip"]
    itinerary = state["itinerary"].model_copy(deep=True)

    warnings = []

    expected_duration = (trip.endDate - trip.startDate).days + 1

    expected_days = list(range(1, expected_duration + 1))
    actual_days = [day.day for day in itinerary.days]

    if itinerary.duration != expected_duration:
        warnings.append("The itinerary duration is incorrect.")

    if actual_days != expected_days:
        warnings.append("The itinerary contains missing or incorrect days.")

    if itinerary.currency != "CAD":
        warnings.append("The itinerary currency is not CAD.")

    if itinerary.destination.casefold() != trip.destination.casefold():
        warnings.append("The destination may not match the request.")

    for day in itinerary.days:
        calculated_cost = round(
            sum(activity.estimated_cost for activity in day.activities),
            2,
        )

        if abs(day.estimated_cost - calculated_cost) > 0.01:
            warnings.append(f"Day {day.day}: activity cost corrected.")

        day.estimated_cost = calculated_cost

    total = round(
        sum(day.estimated_cost for day in itinerary.days)
        + itinerary.accommodation_estimate
        + itinerary.transportation_estimate
        + itinerary.food_estimate,
        2,
    )

    if abs(itinerary.total_estimated_cost - total) > 0.01:
        warnings.append("Total estimated cost was corrected.")

    itinerary.total_estimated_cost = total

    if total > float(trip.budget):
        difference = round(total - float(trip.budget), 2)

        warnings.append(f"The itinerary exceeds your budget by {difference:.2f} CAD.")

    return {
        "itinerary": itinerary,
        "warnings": warnings,
        "completed_agents": [
            *state.get("completed_agents", []),
            "validation",
        ],
    }
