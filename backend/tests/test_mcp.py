import asyncio

import pytest

from app.mcp_tools.budget import analyze_budget
from app.mcp_tools.client import (
    discover_tools,
    run_budget_tool,
)


@pytest.fixture
def budget_arguments():
    return {
        "total_budget": 1900,
        "accommodation": 500,
        "transportation": 120,
        "food": 480,
        "activities": 460,
        "travelers": 4,
        "duration": 6,
    }


def test_budget_analysis(budget_arguments):
    result = analyze_budget(**budget_arguments)

    assert result["total_cost"] == 1560
    assert result["remaining_budget"] == 340
    assert result["within_budget"] is True
    assert result["budget_utilization"] == 82.11
    assert result["prices_verified"] is False


def test_cost_per_traveler(budget_arguments):
    result = analyze_budget(**budget_arguments)

    assert result["cost_per_traveler"] == 390
    assert result["daily_cost_per_traveler"] == 65


def test_over_budget(budget_arguments):
    budget_arguments["total_budget"] = 1000

    result = analyze_budget(**budget_arguments)

    assert result["within_budget"] is False
    assert result["remaining_budget"] == -560
    assert len(result["warnings"]) > 0


def test_near_budget_limit(budget_arguments):
    budget_arguments["total_budget"] = 1600

    result = analyze_budget(**budget_arguments)

    assert result["within_budget"] is True
    assert len(result["warnings"]) > 0


def test_invalid_budget(budget_arguments):
    budget_arguments["total_budget"] = 0

    with pytest.raises(ValueError):
        analyze_budget(**budget_arguments)


def test_invalid_travelers(budget_arguments):
    budget_arguments["travelers"] = 0

    with pytest.raises(ValueError):
        analyze_budget(**budget_arguments)


def test_negative_cost(budget_arguments):
    budget_arguments["food"] = -100

    with pytest.raises(ValueError):
        analyze_budget(**budget_arguments)


def test_mcp_tool_discovery():
    tools = asyncio.run(discover_tools())

    assert "calculate_travel_budget" in tools


def test_mcp_tool_execution(budget_arguments):
    result = run_budget_tool(budget_arguments)

    assert result["total_cost"] == 1560
    assert result["remaining_budget"] == 340
    assert result["within_budget"] is True
