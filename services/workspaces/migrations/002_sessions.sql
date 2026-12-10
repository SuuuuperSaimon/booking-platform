-- depends: 001_users

CREATE TABLE sessions (
    id UUID PRIMARY KEY,
    user_id UUID NOT NULL,
    token_hash BYTEA NOT NULL UNIQUE,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    expires_at TIMESTAMPTZ NOT NULL,
    revoked_at TIMESTAMPTZ,

    FOREIGN KEY (user_id) REFERENCES users(id)
);

CREATE INDEX sessions_expires_at_idx ON sessions(expires_at);