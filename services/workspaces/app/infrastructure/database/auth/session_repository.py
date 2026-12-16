class SessionRepository:
    def __init__(self, connection):
        self.connection = connection
        self.cur = self.connection.cursor()

    def save(self, session):
        self.cur.execute(
            """
            INSERT INTO sessions (
                id,
                user_id,
                token_hash,
                expires_at,
                revoked_at
            ) VALUES (%s, %s, %s, %s, %s)   
            """,
            (
                session.id,
                session.user_id,
                session.token_hash,
                session.expires_at,
                session.revoked_at,
            ),
        )

    def get_session(self, session_id):
        cur = self.cur.execute("SELECT * FROM sessions WHERE id = %s", (session_id,))

        return cur.fetchone()

    def get_by_token_hash(self, token_hash: bytes):
        cur = self.cur.execute(
            """
            SELECT id, user_id, expires_at, revoked_at
            FROM sessions 
            WHERE token_hash = %s
            """,
            (token_hash,),
        )

        return cur.fetchone()
