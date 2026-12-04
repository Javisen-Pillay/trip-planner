from app.ai.planner import generate_itinerary
from app.ai.state import TravelState


def planning_agent(state: TravelState) -> dict:
    itinerary = generate_itinerary(
        trip=state["trip"],
        research=state.get("research", ""),
    )

    return {
        "itinerary": itinerary,
        "completed_agents": [
            *state.get("completed_agents", []),
            "planning",
        ],
    }
