from uuid import UUID, uuid4
from datetime import datetime, timezone, timedelta
from psycopg import Connection
from typing import Any
import hashlib

from services.workspaces.app.domain.entity.session import Session
from services.workspaces.app.infrastructure.database.auth.session_repository import SessionRepository


class SessionService:
    def __init__(self, connection: Connection) -> None:
        self.connection = connection
        self.repository = SessionRepository(connection)

    def create_session(
            self,
            user_id: UUID,
            token_data: dict[str, Any]
    ) -> str:
        token_hash = hashlib.sha256(token_data["access_token"].encode("utf-8")).digest()

        session = Session(
            id=uuid4(),
            user_id=user_id,
            token_hash=token_hash,
            expires_at=datetime.now(timezone.utc) + timedelta(seconds=token_data["expires_in"]),
            revoked_at=None
        )

        return self.repository.save(session)

    def get_session(self):
        pass