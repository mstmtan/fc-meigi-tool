import sqlite3
from contextlib import contextmanager
from datetime import date, datetime
from pathlib import Path
from typing import Any, Iterable


DB_PATH = Path(__file__).parent / "fc_members.db"


def _to_iso(value: Any) -> str:
    if value in (None, ""):
        return ""
    if isinstance(value, (date, datetime)):
        return value.isoformat()[:10]
    return str(value)


@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db() -> None:
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS members (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                fc_group TEXT NOT NULL,
                favorite_artist TEXT DEFAULT '',
                member_number TEXT DEFAULT '',
                email TEXT DEFAULT '',
                password TEXT DEFAULT '',
                phone TEXT DEFAULT '',
                address TEXT DEFAULT '',
                birthday TEXT DEFAULT '',
                join_date TEXT DEFAULT '',
                renewal_date TEXT DEFAULT '',
                memo TEXT DEFAULT '',
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL UNIQUE,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS results (
                member_id INTEGER NOT NULL,
                event_id INTEGER NOT NULL,
                result TEXT DEFAULT '',
                PRIMARY KEY (member_id, event_id),
                FOREIGN KEY (member_id) REFERENCES members(id) ON DELETE CASCADE,
                FOREIGN KEY (event_id) REFERENCES events(id) ON DELETE CASCADE
            )
            """
        )


def list_members() -> list[sqlite3.Row]:
    with get_connection() as conn:
        return conn.execute("SELECT * FROM members ORDER BY renewal_date ASC, id DESC").fetchall()


def get_member(member_id: int) -> sqlite3.Row | None:
    with get_connection() as conn:
        return conn.execute("SELECT * FROM members WHERE id = ?", (member_id,)).fetchone()


def create_member(data: dict[str, Any]) -> int:
    columns = [
        "name",
        "fc_group",
        "favorite_artist",
        "member_number",
        "email",
        "password",
        "phone",
        "address",
        "birthday",
        "join_date",
        "renewal_date",
        "memo",
    ]
    values = [_to_iso(data.get(column, "")) for column in columns]
    with get_connection() as conn:
        cur = conn.execute(
            f"INSERT INTO members ({','.join(columns)}) VALUES ({','.join(['?'] * len(columns))})",
            values,
        )
        return int(cur.lastrowid)


def update_member(member_id: int, data: dict[str, Any]) -> None:
    columns = [
        "name",
        "fc_group",
        "favorite_artist",
        "member_number",
        "email",
        "password",
        "phone",
        "address",
        "birthday",
        "join_date",
        "renewal_date",
        "memo",
    ]
    values = [_to_iso(data.get(column, "")) for column in columns]
    assignments = ", ".join([f"{column} = ?" for column in columns])
    with get_connection() as conn:
        conn.execute(
            f"UPDATE members SET {assignments}, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
            [*values, member_id],
        )


def delete_member(member_id: int) -> None:
    with get_connection() as conn:
        conn.execute("DELETE FROM results WHERE member_id = ?", (member_id,))
        conn.execute("DELETE FROM members WHERE id = ?", (member_id,))


def list_events() -> list[sqlite3.Row]:
    with get_connection() as conn:
        return conn.execute("SELECT * FROM events ORDER BY id").fetchall()


def create_event(name: str) -> int:
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("公演名を入力してください。")
    with get_connection() as conn:
        cur = conn.execute("INSERT OR IGNORE INTO events (name) VALUES (?)", (clean_name,))
        if cur.lastrowid:
            return int(cur.lastrowid)
        row = conn.execute("SELECT id FROM events WHERE name = ?", (clean_name,)).fetchone()
        return int(row["id"])


def delete_event(event_id: int) -> None:
    with get_connection() as conn:
        conn.execute("DELETE FROM results WHERE event_id = ?", (event_id,))
        conn.execute("DELETE FROM events WHERE id = ?", (event_id,))


def list_results() -> list[sqlite3.Row]:
    with get_connection() as conn:
        return conn.execute("SELECT * FROM results").fetchall()


def save_results(rows: Iterable[dict[str, Any]]) -> None:
    with get_connection() as conn:
        for row in rows:
            conn.execute(
                """
                INSERT INTO results (member_id, event_id, result)
                VALUES (?, ?, ?)
                ON CONFLICT(member_id, event_id)
                DO UPDATE SET result = excluded.result
                """,
                (row["member_id"], row["event_id"], row.get("result", "")),
            )


def replace_members(rows: list[dict[str, Any]]) -> None:
    with get_connection() as conn:
        conn.execute("DELETE FROM results")
        conn.execute("DELETE FROM members")
        for row in rows:
            create_values = {
                "name": row.get("name", ""),
                "fc_group": row.get("fc_group", ""),
                "favorite_artist": row.get("favorite_artist", ""),
                "member_number": row.get("member_number", ""),
                "email": row.get("email", ""),
                "password": row.get("password", ""),
                "phone": row.get("phone", ""),
                "address": row.get("address", ""),
                "birthday": row.get("birthday", ""),
                "join_date": row.get("join_date", ""),
                "renewal_date": row.get("renewal_date", ""),
                "memo": row.get("memo", ""),
            }
            columns = list(create_values.keys())
            values = [_to_iso(create_values[column]) for column in columns]
            conn.execute(
                f"INSERT INTO members ({','.join(columns)}) VALUES ({','.join(['?'] * len(columns))})",
                values,
            )
