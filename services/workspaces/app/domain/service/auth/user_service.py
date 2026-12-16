import jwt
import os
import hashlib

from datetime import datetime, timezone

from services.workspaces.app.domain.error.user.invalid_user_session_error import InvalidUserSessionError
from services.workspaces.app.infrastructure.database.auth.session_repository import SessionRepository
from services.workspaces.app.infrastructure.database.db_connnector import DbConnector
from services.workspaces.app.infrastructure.database.auth.user_repository import UserRepository


class UserService:
    def __init__(self):
        self.conn = DbConnector()

    def get_user_data(self, token: str) -> dict[str, str]:
        try:
            claims = jwt.decode(
                jwt=token,
                key=os.getenv('JWT_SECRET'),
                algorithms=["HS256"],
                options={"require": ["sub", "exp"]},
            )
        except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
            raise InvalidUserSessionError

        token_hash = hashlib.sha256(token.encode("utf-8")).digest()

        with self.conn.connect() as connection:
            sessions = SessionRepository(connection)
            session = sessions.get_by_token_hash(token_hash)

            if session is None:
                raise InvalidUserSessionError()

            if session["revoked_at"] is not None:
                raise InvalidUserSessionError()

            if session["expires_at"] <= datetime.now(timezone.utc):
                raise InvalidUserSessionError()

            if str(session["user_id"]) != claims["sub"]:
                raise InvalidUserSessionError()

            users = UserRepository(connection)
            user = users.get_by_id(str(session["user_id"]))

            return {
                "id": str(user["id"]),
                "email": user["email"],
                "username": user["username"],
            }
