from __future__ import annotations

from datetime import date, timedelta

from ..db import get_connection


def total_minutes_last_days(days: int = 7) -> int:
    start = date.today() - timedelta(days=days - 1)
    with get_connection() as conn:
        row = conn.execute(
            """
            SELECT COALESCE(SUM(minutes), 0) AS total
            FROM sessions
            WHERE session_date >= ?
            """,
            (start.isoformat(),),
        ).fetchone()
    return int(row["total"])


def total_minutes_today() -> int:
    today = date.today().isoformat()
    with get_connection() as conn:
        row = conn.execute(
            """
            SELECT COALESCE(SUM(minutes), 0) AS total
            FROM sessions
            WHERE session_date = ?
            """,
            (today,),
        ).fetchone()
    return int(row["total"])
