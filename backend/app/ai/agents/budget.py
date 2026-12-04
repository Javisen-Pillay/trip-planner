import logging

from app.ai.state import TravelState
from app.mcp_tools.client import run_budget_tool

logger = logging.getLogger(__name__)


def budget_agent(state: TravelState) -> dict:

    trip = state["trip"]
    itinerary = state["itinerary"]

    activities = sum(day.estimated_cost for day in itinerary.days)

    arguments = {
        "total_budget": float(trip.budget),
        "accommodation": itinerary.accommodation_estimate,
        "transportation": itinerary.transportation_estimate,
        "food": itinerary.food_estimate,
        "activities": activities,
        "travelers": trip.travelers,
        "duration": (trip.endDate - trip.startDate).days + 1,
    }

    warnings = list(state.get("warnings", []))

    try:
        analysis = run_budget_tool(arguments)

        warnings.extend(analysis.get("warnings", []))

        return {
            "budget_analysis": analysis,
            "warnings": list(dict.fromkeys(warnings)),
            "completed_agents": [
                *state.get("completed_agents", []),
                "budget_mcp",
            ],
        }

    except Exception as exc:  # noqa: BLE001
        logger.warning(
            "MCP budget analysis unavailable: %s",
            type(exc).__name__,
        )

        warnings.append("Additional budget analysis is unavailable.")

        return {
            "budget_analysis": {},
            "warnings": warnings,
        }
