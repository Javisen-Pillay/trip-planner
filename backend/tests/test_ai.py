from datetime import date, timedelta
from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services.demo_service import DemoRateLimiter


@pytest.fixture
def ai_client(override_database):
    with TestClient(app) as client:
        credentials = {
            "email": "ai@example.com",
            "password": "TestPassword123!",
        }

        registration = client.post(
            "/api/v1/auth/register",
            json={
                "full_name": "AI Test User",
                **credentials,
            },
        )

        assert registration.status_code == 201

        login = client.post(
            "/api/v1/auth/login",
            json=credentials,
        )

        assert login.status_code == 200

        token = login.json()["access_token"]

        client.headers["Authorization"] = f"Bearer {token}"

        yield client


@pytest.fixture
def trip_request():
    start = date.today() + timedelta(days=30)

    return {
        "destination": "Paris, France",
        "departureCity": "Ottawa, Canada",
        "startDate": start.isoformat(),
        "endDate": start.isoformat(),
        "budget": 2500,
        "travelers": 1,
        "interests": ["Culture"],
    }


@pytest.fixture
def workflow_result():
    return {
        "itinerary": {
            "destination": "Paris, France",
            "summary": "A cultural trip to Paris.",
            "duration": 1,
            "currency": "CAD",
            "days": [
                {
                    "day": 1,
                    "title": "Explore Paris",
                    "activities": [
                        {
                            "name": "Museum visit",
                            "description": "Explore art.",
                            "location": "Paris",
                            "time": "Morning",
                            "estimated_cost": 30,
                        },
                        {
                            "name": "City walk",
                            "description": "Explore the city.",
                            "location": "Paris",
                            "time": "Afternoon",
                            "estimated_cost": 0,
                        },
                    ],
                    "estimated_cost": 30,
                }
            ],
            "accommodation_estimate": 150,
            "transportation_estimate": 1200,
            "food_estimate": 50,
            "total_estimated_cost": 1430,
            "travel_tips": ["Verify prices before traveling."],
        },
        "warnings": [],
        "completed_agents": [
            "research",
            "planning",
            "validation",
            "budget_mcp",
        ],
        "travel_data": {},
        "retrieved_documents": [],
        "budget_analysis": {},
    }


def test_generate_and_save_ai_trip(
    ai_client,
    trip_request,
    workflow_result,
):
    with patch(
        "app.api.ai.run_travel_workflow",
        return_value=workflow_result,
    ) as workflow:
        response = ai_client.post(
            "/api/v1/ai/generate",
            json=trip_request,
        )

        assert response.status_code == 200

        data = response.json()
        trip_id = data["trip_id"]

        assert trip_id > 0
        assert data["status"] == "success"

        saved = ai_client.get(f"/api/v1/trips/{trip_id}")

        assert saved.status_code == 200
        assert saved.json()["status"] == "completed"

        itinerary = saved.json()["itineraryData"]

        assert itinerary["trip_id"] == trip_id
        assert itinerary["itinerary"]["destination"] == ("Paris, France")

        assert itinerary["itinerary"]["total_estimated_cost"] == 1430

        workflow.assert_called_once()


def test_ai_requires_authentication(trip_request):
    with (
        TestClient(app) as client,
        patch("app.api.ai.run_travel_workflow") as workflow,
    ):
        response = client.post(
            "/api/v1/ai/generate",
            json=trip_request,
        )

        assert response.status_code == 401
        workflow.assert_not_called()


def test_failed_generation_is_not_saved(
    ai_client,
    trip_request,
):
    with patch(
        "app.api.ai.run_travel_workflow",
        side_effect=RuntimeError("Generation failed"),
    ):
        response = ai_client.post(
            "/api/v1/ai/generate",
            json=trip_request,
        )

        assert response.status_code == 503

    saved = ai_client.get("/api/v1/trips")

    assert saved.status_code == 200
    assert saved.json() == []


def test_ai_duration_limit(ai_client, trip_request):
    start = date.fromisoformat(trip_request["startDate"])

    trip_request["endDate"] = (start + timedelta(days=10)).isoformat()

    with patch("app.api.ai.run_travel_workflow") as workflow:
        response = ai_client.post(
            "/api/v1/ai/generate",
            json=trip_request,
        )

        assert response.status_code == 422
        workflow.assert_not_called()


def test_invalid_ai_budget(ai_client, trip_request):
    trip_request["budget"] = -100

    with patch("app.api.ai.run_travel_workflow") as workflow:
        response = ai_client.post(
            "/api/v1/ai/generate",
            json=trip_request,
        )

        assert response.status_code == 422
        workflow.assert_not_called()


def test_updating_trip_clears_itinerary(
    ai_client,
    trip_request,
    workflow_result,
):
    with patch(
        "app.api.ai.run_travel_workflow",
        return_value=workflow_result,
    ):
        response = ai_client.post(
            "/api/v1/ai/generate",
            json=trip_request,
        )

    assert response.status_code == 200

    trip_id = response.json()["trip_id"]

    trip_request["budget"] = 3000

    updated = ai_client.put(
        f"/api/v1/trips/{trip_id}",
        json=trip_request,
    )

    assert updated.status_code == 200
    assert updated.json()["status"] == "pending"
    assert updated.json()["itineraryData"] is None


@pytest.fixture(autouse=True)
def reset_ai_limiter(monkeypatch):
    limiter = DemoRateLimiter()

    monkeypatch.setattr(
        "app.api.ai.demo_limiter",
        limiter,
    )

    return limiter


def test_public_demo_generation(
    trip_request,
    workflow_result,
):
    with (
        TestClient(app) as client,
        patch(
            "app.api.ai.run_travel_workflow",
            return_value=workflow_result,
        ) as workflow,
    ):
        response = client.post(
            "/api/v1/ai/demo",
            json=trip_request,
        )

        assert response.status_code == 200
        assert response.json()["status"] == "success"
        assert response.json()["trip_id"] is None

        workflow.assert_called_once()


def test_public_demo_rate_limit(
    trip_request,
    reset_ai_limiter,
):
    assert reset_ai_limiter.acquire()

    try:
        with (
            TestClient(app) as client,
            patch("app.api.ai.run_travel_workflow") as workflow,
        ):
            response = client.post(
                "/api/v1/ai/demo",
                json=trip_request,
            )

            assert response.status_code == 429
            workflow.assert_not_called()
    finally:
        reset_ai_limiter.release()


def test_demo_hourly_limit():
    limiter = DemoRateLimiter(
        hourly_limit=2,
        daily_limit=5,
    )

    assert limiter.acquire()
    limiter.release()

    assert limiter.acquire()
    limiter.release()

    assert not limiter.acquire()


def test_demo_concurrent_generation_limit():
    limiter = DemoRateLimiter()

    assert limiter.acquire()
    assert not limiter.acquire()

    limiter.release()

    assert limiter.acquire()
    limiter.release()
