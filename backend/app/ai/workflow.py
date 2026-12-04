from langgraph.graph import END, START, StateGraph

from app.ai.agents.budget import budget_agent
from app.ai.agents.planning import planning_agent
from app.ai.agents.research import research_agent
from app.ai.agents.validation import validation_agent
from app.ai.state import TravelState
from app.schemas.trip import TripRequest


def build_workflow():

    graph = StateGraph(TravelState)

    graph.add_node(
        "research",
        research_agent,
    )

    graph.add_node(
        "planning",
        planning_agent,
    )

    graph.add_node(
        "validation",
        validation_agent,
    )

    graph.add_node(
        "budget_mcp",
        budget_agent,
    )

    graph.add_edge(START, "research")

    graph.add_edge(
        "research",
        "planning",
    )

    graph.add_edge(
        "planning",
        "validation",
    )

    graph.add_edge(
        "validation",
        "budget_mcp",
    )

    graph.add_edge(
        "budget_mcp",
        END,
    )

    return graph.compile()


travel_workflow = build_workflow()


def run_travel_workflow(
    trip: TripRequest,
) -> TravelState:

    return travel_workflow.invoke(
        {
            "trip": trip,
            "warnings": [],
            "completed_agents": [],
        }
    )
