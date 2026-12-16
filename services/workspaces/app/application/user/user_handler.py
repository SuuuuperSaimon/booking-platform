from wsgiref.types import WSGIEnvironment

from services.workspaces.app.domain.service.auth.user_service import UserService
from services.workspaces.app.domain.error.user.invalid_user_session_error import InvalidUserSessionError


class UserHandler:
    def __init__(self):
        self.service = UserService()

    def handle_user_data(self, environ: WSGIEnvironment):
        auth = environ.get('HTTP_AUTHORIZATION', "")
        parts = auth.split()

        if len(parts) != 2 or parts[0].lower() != "bearer":
            return 401, {"error": "Bearer token required"}

        try:
            response = self.service.get_user_data(token=parts[1])
        except InvalidUserSessionError:
            return 401, {"error": "Invalid or expired token"}

        return 200, response

