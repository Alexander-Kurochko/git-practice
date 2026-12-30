import os
import psycopg


def get_user(user_id):
    with psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "devops_db"),
        user=os.getenv("DB_USER", "appuser"),
        password=os.getenv("DB_PASSWORD")
    ) as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT name FROM users WHERE id = %s",
                (user_id,)
            )
            result = cur.fetchone()

    return result[0] if result else None
