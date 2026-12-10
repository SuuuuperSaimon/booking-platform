from services.workspaces.app.domain.entity.session import Session
from datetime import datetime, timezone
import hashlib

def test_successful() -> None:
    id = 'some-random-uuid'
    user_id = 'some-random-user-uuid'
    token_hash = hashlib.sha256(b"some-random-token").hexdigest()
    expires_at = datetime.now(timezone.utc)
    revoked_at = None

    user = Session(
        id,
        user_id,
        token_hash,
        expires_at,
        revoked_at
    )

    assert user.id == id
    assert user.user_id == user_id
    assert user.token_hash == token_hash
    assert user.expires_at == expires_at
    assert user.revoked_at == revoked_at