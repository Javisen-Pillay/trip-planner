import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


@pytest.fixture
def user_data():
    return {
        "full_name": "Test User",
        "email": "test@example.com",
        "password": "TestPassword123!",
    }


@pytest.fixture
def registered_user(user_data):
    response = client.post(
        "/api/v1/auth/register",
        json=user_data,
    )

    assert response.status_code == 201
    return response.json()


@pytest.fixture
def auth_headers(registered_user, user_data):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": user_data["email"],
            "password": user_data["password"],
        },
    )

    assert response.status_code == 200

    token = response.json()["access_token"]

    return {"Authorization": f"Bearer {token}"}


def test_register(user_data):
    response = client.post(
        "/api/v1/auth/register",
        json=user_data,
    )

    assert response.status_code == 201

    data = response.json()

    assert data["email"] == user_data["email"]
    assert data["role"] == "user"
    assert data["is_active"] is True
    assert "password" not in data
    assert "hashed_password" not in data


def test_duplicate_registration(registered_user, user_data):
    response = client.post(
        "/api/v1/auth/register",
        json=user_data,
    )

    assert response.status_code == 409


def test_invalid_email(user_data):
    user_data["email"] = "invalid-email"

    response = client.post(
        "/api/v1/auth/register",
        json=user_data,
    )

    assert response.status_code == 422


def test_short_password(user_data):
    user_data["password"] = "123"

    response = client.post(
        "/api/v1/auth/register",
        json=user_data,
    )

    assert response.status_code == 422


def test_login(registered_user, user_data):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": user_data["email"],
            "password": user_data["password"],
        },
    )

    assert response.status_code == 200

    data = response.json()

    assert data["access_token"]
    assert data["token_type"] == "bearer"
    assert data["user"]["email"] == user_data["email"]


def test_wrong_password(registered_user, user_data):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": user_data["email"],
            "password": "WrongPassword123!",
        },
    )

    assert response.status_code == 401


def test_unknown_user():
    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "unknown@example.com",
            "password": "TestPassword123!",
        },
    )

    assert response.status_code == 401


def test_get_current_user(auth_headers):
    response = client.get(
        "/api/v1/auth/me",
        headers=auth_headers,
    )

    assert response.status_code == 200
    assert response.json()["email"] == "test@example.com"


def test_missing_token():
    response = client.get("/api/v1/auth/me")

    assert response.status_code == 401


def test_invalid_token():
    response = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": "Bearer invalid-token"},
    )

    assert response.status_code == 401
