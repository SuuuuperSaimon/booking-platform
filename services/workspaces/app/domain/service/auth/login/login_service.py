from typing import Any

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

from services.workspaces.app.domain.error.user.empty_parameter_error import EmptyParametersError
from services.workspaces.app.domain.service.auth.login.access_token_service import AccessTokenService
from services.workspaces.app.domain.service.auth.login.session_service import SessionService
from services.workspaces.app.infrastructure.database.db_connnector import DbConnector
from services.workspaces.app.infrastructure.database.auth.user_repository import UserRepository

from services.workspaces.app.domain.error.user.invalid_credentials_error import InvalidCredentialsError


class LoginService:
    def __init__(self):
        self.connection = DbConnector()
        self.hasher = PasswordHasher()
        self.access_token = AccessTokenService()

    def login(self, data) -> dict[str, Any]:
        required_fields = ("email", "password")
        empty_parameters: list[str] = []

        for field in required_fields:
            if data[field] == "":
                empty_parameters.append(field)

        if empty_parameters:
            raise EmptyParametersError(empty_parameters)

        with self.connection.connect() as connection:
            users = UserRepository(connection)

            user = users.find_user_by_email(data["email"])

            if user is None:
                raise InvalidCredentialsError()

            user_id = str(user["id"])

            try:
                self.hasher.verify(user["password"], data["password"])
            except VerifyMismatchError:
                raise InvalidCredentialsError() from None

            token_data = self.access_token.generate_access_token(user_id)

            session_service = SessionService(connection)

            session_service.create_session(user_id, token_data)

        return {
            "token": token_data["access_token"],
            "expires_in": token_data["expires_in"],
            "auth": {
                "id": user_id,
                "email": user["email"],
            }
        }

