class Session:
    def __init__(
        self,
        id,
        user_id,
        token_hash,
        expires_at,
        revoked_at
    ):
        self.id = id
        self.user_id = user_id
        self.token_hash = token_hash
        self.expires_at = expires_at
        self.revoked_at = revoked_at

