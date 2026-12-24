
import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


# ----------------------------------------
# 1. Homepage Tests
# ----------------------------------------

def test_homepage_returns_successful_response(client):
    response = client.get("/")

    assert response.status_code == 200


def test_homepage_displays_application_heading(client):
    response = client.get("/")

    assert b"Password Generator" in response.data


# ----------------------------------------
# 2. Password Generation API Tests
# ----------------------------------------

def test_generate_password_with_valid_configuration(client):
    payload = {
        "length": 12,
        "options": {
            "uppercase": True,
            "lowercase": True,
            "numbers": True,
            "symbols": True
        }
    }

    response = client.post("/generate", json=payload)

    assert response.status_code == 200

    result = response.get_json()

    assert "password" in result
    assert len(result["password"]) == 12


def test_generate_password_with_minimum_length(client):
    payload = {
        "length": 8,
        "options": {
            "uppercase": True,
            "lowercase": True,
            "numbers": True,
            "symbols": True
        }
    }

    response = client.post("/generate", json=payload)

    assert response.status_code == 200
    assert len(response.get_json()["password"]) == 8


def test_generate_password_with_maximum_length(client):
    payload = {
        "length": 64,
        "options": {
            "uppercase": True,
            "lowercase": True,
            "numbers": True,
            "symbols": True
        }
    }

    response = client.post("/generate", json=payload)

    assert response.status_code == 200
    assert len(response.get_json()["password"]) == 64


# ----------------------------------------
# 3. Negative API Tests
# ----------------------------------------

@pytest.mark.parametrize("invalid_length", [0, 7, 65, -1])
def test_generate_password_with_invalid_length(client, invalid_length):
    payload = {
        "length": invalid_length,
        "options": {
            "uppercase": True,
            "lowercase": True,
            "numbers": True,
            "symbols": True
        }
    }

    response = client.post("/generate", json=payload)

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_generate_password_without_character_selection(client):
    payload = {
        "length": 12,
        "options": {
            "uppercase": False,
            "lowercase": False,
            "numbers": False,
            "symbols": False
        }
    }

    response = client.post("/generate", json=payload)

    assert response.status_code == 400
    assert "error" in response.get_json()


def test_generate_password_with_missing_options(client):
    payload = {
        "length": 12
    }

    response = client.post("/generate", json=payload)

    assert response.status_code == 400


def test_generate_password_with_invalid_request_body(client):
    response = client.post(
        "/generate",
        data="invalid json",
        content_type="application/json"
    )

    assert response.status_code == 400


def test_generate_password_with_non_json_request(client):
    response = client.post(
        "/generate",
        data="some text",
        content_type="text/plain"
    )

    assert response.status_code == 400
