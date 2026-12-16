import json

from wsgiref.types import WSGIEnvironment

from services.workspaces.app.domain.service.auth.login.login_service import (
    LoginService,
)
from services.workspaces.app.domain.error.user.invalid_credentials_error import InvalidCredentialsError


class LoginHandler:
    def __init__(self) -> None:
        self.service = LoginService()

    def handle_login_user(self, environ: WSGIEnvironment):
        content_type = environ.get("CONTENT_TYPE", "")
        media_type = content_type.split(";", 1)[0].strip().lower()

        if media_type != "application/json":
            return 415, {"error": "Content-Type must be application/json"}

        length = int(environ.get("CONTENT_LENGTH"))
        raw_body = environ["wsgi.input"].read(length)

        try:
            data = json.loads(raw_body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            return 400, {"error": "Invalid JSON"}

        try:
            response = self.service.login(data)
        except InvalidCredentialsError:
            return 401, {"error": "Invalid email or password"}

        return 200, response