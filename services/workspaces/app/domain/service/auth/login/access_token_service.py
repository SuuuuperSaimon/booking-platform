import jwt
from datetime import datetime, timedelta, timezone
import os
from typing import Any

class AccessTokenService:
    def __init__(self) -> None:
        self.secret_key = os.environ["JWT_SECRET"]
        self.ttl_seconds = 6200

    def generate_access_token(self, user_id: str) -> dict[str, Any]:
        now = datetime.now(timezone.utc)

        expires_at = now + timedelta(seconds=self.ttl_seconds)

        payload = {
            'sub': user_id,
            'exp': expires_at,
        }

        token = jwt.encode(
            payload,
            self.secret_key,
            algorithm='HS256'
        )

        return {
            'access_token': token,
            'expires_in': self.ttl_seconds,
        }
