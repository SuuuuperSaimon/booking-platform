from unittest.mock import MagicMock
from uuid import UUID

import pytest

from services.workspaces.app.domain.service.login.session_service import SessionService
import services.workspaces.app.infrastructure.database.auth.session_repository as repository

def test_successful(monkeypatch: pytest.MonkeyPatch) -> None:
    session_id = 'some_id'
    save_mock = MagicMock()
    save_mock.save.return_value = session_id

    monkeypatch.setattr(
        repository.SessionRepository,
        'save',
        save_mock
    )

    connection = MagicMock()
    connection.__enter__.return_value = connection

    service = SessionService(connection)

    service.connection = connection
    service.connection.connect.return_value = connection


