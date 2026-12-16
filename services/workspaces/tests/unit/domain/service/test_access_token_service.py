from datetime import datetime, timezone, timedelta
import os
import jwt
from services.workspaces.app.domain.service.auth.login.access_token_service import AccessTokenService


def test_successful() -> None:
    ttl_seconds = 6200
    user_id = 'some-user-id'

    expires_at = datetime.now(timezone.utc) + timedelta(seconds=ttl_seconds)

    payload = {
        'sub': user_id,
        'exp': expires_at,
    }

    token = jwt.encode(
        payload,
        os.environ["JWT_SECRET"],
        algorithm='HS256'
    )

    expected_result = {
        'access_token': token,
        'expires_in': ttl_seconds,
    }

    service = AccessTokenService()

    result = service.generate_access_token(user_id)

    assert result == expected_result