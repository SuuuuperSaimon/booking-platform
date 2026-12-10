from uuid import uuid4

import pytest

def test_successful(config, registered_user) -> None:
    response = config.post_json(
        url="/auth/login",
        params=registered_user,
        status=200,
    )

    assert response.json["auth"]["email"] == registered_user["email"]
    assert isinstance(response.json["token"], str)
    assert response.json["token"] != ""

def test_failed_with_credentials(config) -> None:
    response = config.post_json(
        url="/auth/login",
        params={
            "email": "adasdka;d",
            "password": "oadpoaidaosd",
        },
        status=401,
    )

    assert response.json == {
        "error": "Invalid email or password",
    }

@pytest.fixture
def registered_user(config):
    email = f"test-{uuid4()}@example.com"
    password = "test-password-123"

    config.post_json(
        "/users",
        {
            "email": email,
            "password": password,
            "username": "Test user",
        },
        status=201,
    )

    return {
        "email": email,
        "password": password,
    }


