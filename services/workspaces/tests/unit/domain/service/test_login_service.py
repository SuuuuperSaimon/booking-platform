from datetime import datetime, timezone
from uuid import UUID
from unittest.mock import MagicMock, Mock

import pytest

from services.workspaces.app.domain.error.user.empty_parameter_error import EmptyParametersError
from services.workspaces.app.domain.service.auth.login.login_service import LoginService
import services.workspaces.app.infrastructure.database.auth.user_repository as repository
from services.workspaces.app.domain.error.user.invalid_credentials_error import InvalidCredentialsError


def test_successful(monkeypatch: pytest.MonkeyPatch) -> None:
    data = {"email": "test@mail.com", "password": "test-password"}

    expected_user = {
        "id": UUID("a2ae8b09-b8ec-4906-bf1b-1ed5f03033bc"),
        "email": data["email"],
        "password": data["password"],
        "username": "Alex",
        "created_at": datetime(2026, 1, 1, tzinfo=timezone.utc),
    }

    expected_token = {
        "access_token": "test-token",
        "expires_in": 3600,
    }

    find_by_email_mock = Mock()
    find_by_email_mock.return_value = expected_user

    monkeypatch.setattr(
        repository.UserRepository,
        'find_user_by_email',
        find_by_email_mock
    )

    service = LoginService()

    connection = MagicMock()
    connection.__enter__.return_value = connection
    service.connection = connection
    service.connection.connect.return_value = connection

    service.hasher = Mock()
    service.hasher.verify.return_value = True
    service.access_token = Mock()
    service.access_token.generate_access_token.return_value = expected_token

    result = service.login(data)

    assert result == {
        "token": expected_token["access_token"],
        "expires_in": expected_token["expires_in"],
        "auth": {
            "id": str(expected_user["id"]),
            "email": expected_user["email"],
        }
    }

@pytest.mark.parametrize(
    "empty_field",
    ["email", "password"]
)
def test_failed_with_empty_parameters(empty_field: str) -> None:
    data = {"email": "test@mail.com", "password": "test-password"}
    data[empty_field] = ""

    service = LoginService()
    service.connection = Mock()
    service.hasher = Mock()
    service.access_token = Mock()

    with pytest.raises(EmptyParametersError) as error:
        service.login(data)

    assert str(error.value) == f"{empty_field} cannot be empty"

    service.connection.connect.assert_not_called()
    service.hasher.verify.assert_not_called()
    service.access_token.generate_access_token.assert_not_called()

def test_failed_with_user_not_found(monkeypatch: pytest.MonkeyPatch) -> None:
    data = {"email": "test-email", "password": "test-password"}

    find_by_email_mock = Mock()
    find_by_email_mock.return_value = None

    monkeypatch.setattr(
        repository.UserRepository,
        'find_user_by_email',
        find_by_email_mock
    )

    service = LoginService()

    connection = MagicMock()
    connection.__enter__.return_value = connection
    service.connection = connection
    service.connection.connect.return_value = connection

    service.hasher = Mock()
    service.access_token = Mock()

    with pytest.raises(InvalidCredentialsError):
        service.login(data)

    service.connection.connect.assert_called_once()
    service.hasher.verify.assert_not_called()
    service.access_token.generate_access_token.assert_not_called()