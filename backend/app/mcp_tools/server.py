from mcp.server.fastmcp import FastMCP

from app.mcp_tools.budget import analyze_budget

mcp = FastMCP("TripPlanner Tools")


@mcp.tool()
def calculate_travel_budget(
    total_budget: float,
    accommodation: float,
    transportation: float,
    food: float,
    activities: float,
    travelers: int,
    duration: int,
) -> dict:
    """
    Analyze estimated travel expenses in CAD.

    Calculate the total cost, remaining budget,
    budget utilization, cost per traveler,
    and budget warnings.

    All supplied prices are unverified estimates.
    """

    return analyze_budget(
        total_budget=total_budget,
        accommodation=accommodation,
        transportation=transportation,
        food=food,
        activities=activities,
        travelers=travelers,
        duration=duration,
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")
