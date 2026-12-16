from psycopg import Connection
from psycopg.rows import Row

from services.workspaces.app.domain.entity.user import User

class UserRepository:
    def __init__(self, connection: Connection) -> None:
        self.connection = connection
        self.cur = self.connection.cursor()

    def get_by_id(self, id: str) -> Row | None:
        cur = self.cur.execute(
            """
            SELECT u.id, u.email, u.display_name as username 
            FROM users AS u 
            WHERE u.id = %s
            """,
            (id,)
        )

        return cur.fetchone()

    def find_user_by_email(self, email: str) -> Row | None:
        cur = self.cur.execute(
            """
            SELECT u.id, u.email, u.password, u.display_name as username 
            FROM users AS u 
            WHERE u.email = %s
            """,
            (email,)
        )

        return cur.fetchone()

    def find_user_by_username(self, username: str) -> Row | None:
        cur = self.cur.execute(
            """
            SELECT u.id, u.email, u.display_name
            FROM users AS u
            WHERE display_name = %s
            """,
            (username,)
        )

        return cur.fetchone()

    def create_user(self, user: User) -> Row | None:
        self.cur.execute(
            """
            INSERT INTO users (
                id,
                email,
                password,
                display_name
            ) VALUES (%s, %s, %s, %s)
            RETURNING id, display_name AS username, created_at
            """,
            (
                user.id,
                user.email,
                user.password,
                user.username,
            ),
        )

        created_user = self.cur.fetchone()

        if created_user is None:
            raise RuntimeError("INSERT did not return the created auth")

        return created_user

