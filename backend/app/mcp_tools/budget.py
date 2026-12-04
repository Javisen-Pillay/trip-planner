import math


def analyze_budget(
    total_budget: float,
    accommodation: float,
    transportation: float,
    food: float,
    activities: float,
    travelers: int,
    duration: int,
) -> dict:

    amounts = [
        total_budget,
        accommodation,
        transportation,
        food,
        activities,
    ]

    if not all(math.isfinite(value) for value in amounts):
        raise ValueError("Amounts must be finite.")

    if total_budget <= 0:
        raise ValueError("Budget must be positive.")

    if travelers < 1 or duration < 1:
        raise ValueError("Travelers and duration must be positive.")

    if any(value < 0 for value in amounts):
        raise ValueError("Costs cannot be negative.")

    total_cost = round(
        accommodation + transportation + food + activities,
        2,
    )

    remaining_budget = round(
        total_budget - total_cost,
        2,
    )

    utilization = round(
        total_cost / total_budget * 100,
        2,
    )

    warnings = []

    if remaining_budget < 0:
        warnings.append("The estimated cost exceeds the budget.")

    elif utilization >= 90:
        warnings.append("Less than 10% of the budget remains.")

    if transportation == 0:
        warnings.append("Transportation costs may be missing.")

    return {
        "currency": "CAD",
        "total_budget": total_budget,
        "total_cost": total_cost,
        "remaining_budget": remaining_budget,
        "budget_utilization": utilization,
        "within_budget": remaining_budget >= 0,
        "cost_per_traveler": round(
            total_cost / travelers,
            2,
        ),
        "daily_cost_per_traveler": round(
            total_cost / travelers / duration,
            2,
        ),
        "warnings": warnings,
        "prices_verified": False,
    }
