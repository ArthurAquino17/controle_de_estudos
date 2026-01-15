from __future__ import annotations

from datetime import date, timedelta

from ..db import get_connection


def current_streak_days() -> int:
    today = date.today()
    streak = 0
    with get_connection() as conn:
        while True:
            day = today - timedelta(days=streak)
            row = conn.execute(
                "SELECT 1 FROM sessions WHERE session_date = ? LIMIT 1",
                (day.isoformat(),),
            ).fetchone()
            if row is None:
                break
            streak += 1
    return streak
