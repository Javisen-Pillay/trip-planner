from datetime import date, timedelta

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


@pytest.fixture(autouse=True)
def authenticated_client(override_database):
    client.headers.pop("Authorization", None)

    credentials = {
        "email": "traveler@example.com",
        "password": "TestPassword123!",
    }

    registration = client.post(
        "/api/v1/auth/register",
        json={
            "full_name": "Test Traveler",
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

    try:
        yield client
    finally:
        client.headers.pop("Authorization", None)


@pytest.fixture
def valid_trip():
    start = date.today() + timedelta(days=30)
    end = start + timedelta(days=7)

    return {
        "destination": "Paris, France",
        "departureCity": "Ottawa, Canada",
        "startDate": start.isoformat(),
        "endDate": end.isoformat(),
        "budget": 2500,
        "travelers": 2,
        "interests": ["Culture", "Food", "History"],
    }


def test_generate_trip(valid_trip):
    response = client.post(
        "/api/v1/trips/generate",
        json=valid_trip,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "success"
    assert data["destination"] == "Paris, France"
    assert data["duration"] == 8
    assert data["totalBudget"] == 2500
    assert data["dailyBudget"] == 312.5
    assert data["id"] > 0
    assert data["travelers"] == 2


def test_invalid_budget(valid_trip):
    valid_trip["budget"] = -100

    response = client.post(
        "/api/v1/trips/generate",
        json=valid_trip,
    )

    assert response.status_code == 422


def test_invalid_travelers(valid_trip):
    valid_trip["travelers"] = 0

    response = client.post(
        "/api/v1/trips/generate",
        json=valid_trip,
    )

    assert response.status_code == 422


def test_invalid_dates(valid_trip):
    valid_trip["endDate"] = (date.today() + timedelta(days=10)).isoformat()

    response = client.post(
        "/api/v1/trips/generate",
        json=valid_trip,
    )

    assert response.status_code == 422


def test_past_start_date(valid_trip):
    valid_trip["startDate"] = (date.today() - timedelta(days=1)).isoformat()

    response = client.post(
        "/api/v1/trips/generate",
        json=valid_trip,
    )

    assert response.status_code == 422


def test_missing_destination(valid_trip):
    del valid_trip["destination"]

    response = client.post(
        "/api/v1/trips/generate",
        json=valid_trip,
    )

    assert response.status_code == 422


@pytest.fixture
def created_trip(valid_trip):
    response = client.post(
        "/api/v1/trips/generate",
        json=valid_trip,
    )

    assert response.status_code == 200

    return response.json()


def test_get_all_trips(created_trip):
    response = client.get("/api/v1/trips")

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 1
    assert data[0]["id"] == created_trip["id"]
    assert data[0]["destination"] == "Paris, France"


def test_get_trip_by_id(created_trip):
    trip_id = created_trip["id"]

    response = client.get(f"/api/v1/trips/{trip_id}")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == trip_id
    assert data["destination"] == "Paris, France"
    assert data["budget"] == 2500
    assert data["status"] == "pending"


def test_get_nonexistent_trip():
    response = client.get("/api/v1/trips/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Trip not found"


def test_update_trip(created_trip, valid_trip):
    trip_id = created_trip["id"]

    valid_trip["destination"] = "Tokyo, Japan"
    valid_trip["budget"] = 4000
    valid_trip["travelers"] = 3

    response = client.put(
        f"/api/v1/trips/{trip_id}",
        json=valid_trip,
    )

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == trip_id
    assert data["destination"] == "Tokyo, Japan"
    assert data["budget"] == 4000
    assert data["travelers"] == 3

    retrieved = client.get(f"/api/v1/trips/{trip_id}")

    assert retrieved.status_code == 200
    assert retrieved.json()["destination"] == "Tokyo, Japan"


def test_update_nonexistent_trip(valid_trip):
    response = client.put(
        "/api/v1/trips/999999",
        json=valid_trip,
    )

    assert response.status_code == 404


def test_update_with_invalid_budget(created_trip, valid_trip):
    trip_id = created_trip["id"]

    valid_trip["budget"] = -500

    response = client.put(
        f"/api/v1/trips/{trip_id}",
        json=valid_trip,
    )

    assert response.status_code == 422

    retrieved = client.get(f"/api/v1/trips/{trip_id}")

    assert retrieved.json()["budget"] == 2500


def test_delete_trip(created_trip):
    trip_id = created_trip["id"]

    response = client.delete(f"/api/v1/trips/{trip_id}")

    assert response.status_code == 204

    response = client.get(f"/api/v1/trips/{trip_id}")

    assert response.status_code == 404


def test_delete_nonexistent_trip():
    response = client.delete("/api/v1/trips/999999")

    assert response.status_code == 404


def test_empty_trip_list():
    response = client.get("/api/v1/trips")

    assert response.status_code == 200
    assert response.json() == []


def test_trip_pagination(valid_trip):
    for destination in ["Paris", "Tokyo", "London"]:
        valid_trip["destination"] = destination

        response = client.post(
            "/api/v1/trips/generate",
            json=valid_trip,
        )

        assert response.status_code == 200

    response = client.get(
        "/api/v1/trips",
        params={"skip": 0, "limit": 2},
    )

    assert response.status_code == 200
    assert len(response.json()) == 2

    first_page = response.json()

    response = client.get(
        "/api/v1/trips",
        params={"skip": 2, "limit": 2},
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["id"] not in {trip["id"] for trip in first_page}


def test_invalid_pagination():
    response = client.get(
        "/api/v1/trips",
        params={"skip": -1, "limit": 200},
    )

    assert response.status_code == 422


@pytest.mark.parametrize(
    ("method", "path"),
    [
        ("POST", "/api/v1/trips/generate"),
        ("GET", "/api/v1/trips"),
        ("GET", "/api/v1/trips/1"),
        ("PUT", "/api/v1/trips/1"),
        ("DELETE", "/api/v1/trips/1"),
    ],
)
def test_unauthenticated_access(method, path, valid_trip):
    anonymous_client = TestClient(app)

    kwargs = {}

    if method in {"POST", "PUT"}:
        kwargs["json"] = valid_trip

    response = anonymous_client.request(
        method,
        path,
        **kwargs,
    )

    assert response.status_code == 401


@pytest.fixture
def second_user_client(override_database):
    other_client = TestClient(app)

    credentials = {
        "email": "other@example.com",
        "password": "OtherPassword123!",
    }

    registration = other_client.post(
        "/api/v1/auth/register",
        json={
            "full_name": "Other Traveler",
            **credentials,
        },
    )

    assert registration.status_code == 201

    login = other_client.post(
        "/api/v1/auth/login",
        json=credentials,
    )

    assert login.status_code == 200

    token = login.json()["access_token"]

    other_client.headers["Authorization"] = f"Bearer {token}"

    yield other_client

    other_client.close()


def test_cannot_list_other_users_trips(
    created_trip,
    second_user_client,
):
    response = second_user_client.get("/api/v1/trips")

    assert response.status_code == 200
    assert response.json() == []


def test_cannot_view_other_users_trip(
    created_trip,
    second_user_client,
):
    trip_id = created_trip["id"]

    response = second_user_client.get(f"/api/v1/trips/{trip_id}")

    assert response.status_code == 404


def test_cannot_update_other_users_trip(
    created_trip,
    valid_trip,
    second_user_client,
):
    trip_id = created_trip["id"]

    valid_trip["destination"] = "London"

    response = second_user_client.put(
        f"/api/v1/trips/{trip_id}",
        json=valid_trip,
    )

    assert response.status_code == 404

    original = client.get(f"/api/v1/trips/{trip_id}")

    assert original.status_code == 200
    assert original.json()["destination"] == "Paris, France"


def test_cannot_delete_other_users_trip(
    created_trip,
    second_user_client,
):
    trip_id = created_trip["id"]

    response = second_user_client.delete(f"/api/v1/trips/{trip_id}")

    assert response.status_code == 404

    original = client.get(f"/api/v1/trips/{trip_id}")

    assert original.status_code == 200
