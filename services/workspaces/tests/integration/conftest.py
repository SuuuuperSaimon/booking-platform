from uuid import uuid4

import pytest

from webtest import TestApp

from services.workspaces.app.wsgi import App

@pytest.fixture
def config():
    return TestApp(App())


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