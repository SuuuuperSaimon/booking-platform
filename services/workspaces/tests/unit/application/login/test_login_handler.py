import json
from io import BytesIO
from unittest.mock import Mock

from services.workspaces.app.application.auth.login.login_handler import LoginHandler
from services.workspaces.app.domain.error.user.invalid_credentials_error import InvalidCredentialsError


def test_successful() -> None:
    data = {"email": "test@mail.com", "password": "random-password"}
    user_id = "some-id"

    raw_body = json.dumps(data).encode("utf-8")

    environ = {
        "CONTENT_TYPE": "application/json",
        "CONTENT_LENGTH": str(len(raw_body)),
        "wsgi.input": BytesIO(raw_body),
    }

    result = {
        "token": "soma-access-token",
        "expires_in": 6500,
        "auth": {
            "id": user_id,
            "email": data["email"],
        }
    }

    handler = LoginHandler()
    handler.service = Mock()
    handler.service.login.return_value = result

    status, response = handler.handle_login_user(environ)

    assert status == 200
    assert result == response

    handler.service.login.assert_called_once()

def test_failed_with_invalid_json() -> None:
    environ = {
        "CONTENT_TYPE": "application/json",
        "CONTENT_LENGTH": str(len(b'{"email":')),
        "wsgi.input": BytesIO(b'{"email":'),
    }

    handler = LoginHandler()
    handler.service = Mock()

    status, response = handler.handle_login_user(environ)

    assert status == 400
    assert response == {"error": "Invalid JSON"}

    handler.service.create_user.assert_not_called()

def test_failed_with_service_error() -> None:
    data = {"email": "test", "password": "random-password"}

    raw_body = json.dumps(data).encode("utf-8")

    environ = {
        "CONTENT_TYPE": "application/json",
        "CONTENT_LENGTH": str(len(raw_body)),
        "wsgi.input": BytesIO(raw_body),
    }

    handler = LoginHandler()
    handler.service = Mock()
    handler.service.login.side_effect = InvalidCredentialsError()

    status, response = handler.handle_login_user(environ)

    assert status == 401
    assert response == {"error": "Invalid email or password"}

    handler.service.login.assert_called_once_with(data)