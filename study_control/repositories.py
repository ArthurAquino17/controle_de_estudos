from __future__ import annotations

from datetime import date, datetime
from typing import Iterable, List, Optional

from .db import get_connection
from .models import Book, Goal, Session, Topic

_STATUS_MAP = {
    "reading": "reading",
    "planned": "planned",
    "done": "done",
    "Lendo": "reading",
    "Planejado": "planned",
    "Concluido": "done",
}


def _normalize_status(value: str) -> str:
    return _STATUS_MAP.get(value, value)


class SessionRepository:
    def add(self, topic: str, minutes: int, session_date: Optional[str] = None) -> int:
        session_date = session_date or date.today().isoformat()
        with get_connection() as conn:
            cursor = conn.execute(
                "INSERT INTO sessions (topic, minutes, session_date) VALUES (?, ?, ?)",
                (topic, minutes, session_date),
            )
            conn.commit()
            return int(cursor.lastrowid)

    def list_recent(self, limit: int = 20) -> List[Session]:
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT * FROM sessions ORDER BY session_date DESC, id DESC LIMIT ?",
                (limit,),
            ).fetchall()
        return [Session(**row) for row in rows]

    def list_all(self) -> List[Session]:
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT * FROM sessions ORDER BY session_date DESC, id DESC"
            ).fetchall()
        return [Session(**row) for row in rows]

    def minutes_by_day(self, days: int = 14) -> List[tuple[str, int]]:
        with get_connection() as conn:
            rows = conn.execute(
                """
                SELECT session_date AS day, COALESCE(SUM(minutes), 0) AS total
                FROM sessions
                WHERE session_date >= date('now', ?)
                GROUP BY session_date
                ORDER BY session_date
                """,
                (f"-{days - 1} day",),
            ).fetchall()
        return [(row["day"], int(row["total"])) for row in rows]

    def minutes_by_day_range(self, days: int = 70) -> List[tuple[str, int]]:
        with get_connection() as conn:
            rows = conn.execute(
                """
                SELECT session_date AS day, COALESCE(SUM(minutes), 0) AS total
                FROM sessions
                WHERE session_date >= date('now', ?)
                GROUP BY session_date
                ORDER BY session_date
                """,
                (f"-{days - 1} day",),
            ).fetchall()
        return [(row["day"], int(row["total"])) for row in rows]

    def minutes_by_topic(self) -> List[tuple[str, int]]:
        with get_connection() as conn:
            rows = conn.execute(
                """
                SELECT topic, COALESCE(SUM(minutes), 0) AS total
                FROM sessions
                GROUP BY topic
                ORDER BY total DESC
                """
            ).fetchall()
        return [(row["topic"], int(row["total"])) for row in rows]

    def minutes_by_month(self, months: int = 12) -> List[tuple[str, int]]:
        with get_connection() as conn:
            rows = conn.execute(
                """
                SELECT strftime('%Y-%m', session_date) AS month,
                       COALESCE(SUM(minutes), 0) AS total
                FROM sessions
                WHERE session_date >= date('now', ?)
                GROUP BY month
                ORDER BY month
                """,
                (f"-{months - 1} month",),
            ).fetchall()
        return [(row["month"], int(row["total"])) for row in rows]


class GoalRepository:
    def add(self, title: str, target_minutes: int, due_date: Optional[str]) -> int:
        created_at = datetime.utcnow().isoformat(timespec="seconds")
        with get_connection() as conn:
            cursor = conn.execute(
                """
                INSERT INTO goals (title, target_minutes, due_date, created_at)
                VALUES (?, ?, ?, ?)
                """,
                (title, target_minutes, due_date, created_at),
            )
            conn.commit()
            return int(cursor.lastrowid)

    def list_all(self) -> List[Goal]:
        with get_connection() as conn:
            rows = conn.execute(
                "SELECT * FROM goals ORDER BY created_at DESC, id DESC"
            ).fetchall()
        return [Goal(**row) for row in rows]


class TopicRepository:
    def add(self, name: str, notes: Optional[str]) -> int:
        with get_connection() as conn:
            cursor = conn.execute(
                "INSERT INTO topics (name, notes) VALUES (?, ?)",
                (name, notes),
            )
            conn.commit()
            return int(cursor.lastrowid)

    def list_all(self) -> List[Topic]:
        with get_connection() as conn:
            rows = conn.execute("SELECT * FROM topics ORDER BY name").fetchall()
        return [Topic(**row) for row in rows]


class BookRepository:
    def add(
        self,
        title: str,
        author: Optional[str],
        status: str,
        pages_total: Optional[int],
        pages_read: Optional[int],
        topic: Optional[str],
    ) -> int:
        status = _normalize_status(status)
        with get_connection() as conn:
            cursor = conn.execute(
                """
                INSERT INTO books (title, author, status, pages_total, pages_read, topic)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (title, author, status, pages_total, pages_read, topic),
            )
            conn.commit()
            return int(cursor.lastrowid)

    def list_all(self) -> List[Book]:
        with get_connection() as conn:
            rows = conn.execute("SELECT * FROM books ORDER BY id DESC").fetchall()
        books: List[Book] = []
        for row in rows:
            data = dict(row)
            data["status"] = _normalize_status(data["status"])
            books.append(Book(**data))
        return books

    def pages_read_by_topic(self) -> List[tuple[str, int]]:
        with get_connection() as conn:
            rows = conn.execute(
                """
                SELECT COALESCE(topic, 'Sem topico') AS topic,
                       COALESCE(SUM(pages_read), 0) AS total_read
                FROM books
                GROUP BY COALESCE(topic, 'Sem topico')
                ORDER BY total_read DESC
                """
            ).fetchall()
        return [(row["topic"], int(row["total_read"])) for row in rows]

    def progress_by_book(self) -> List[tuple[str, int, int]]:
        with get_connection() as conn:
            rows = conn.execute(
                """
                SELECT title,
                       COALESCE(pages_read, 0) AS read_pages,
                       COALESCE(pages_total, 0) AS total_pages
                FROM books
                ORDER BY id DESC
                """
            ).fetchall()
        return [(row["title"], int(row["read_pages"]), int(row["total_pages"])) for row in rows]

    def status_counts(self) -> List[tuple[str, int]]:
        counts: dict[str, int] = {}
        for book in self.list_all():
            key = _normalize_status(book.status)
            counts[key] = counts.get(key, 0) + 1
        return sorted(counts.items(), key=lambda item: item[1], reverse=True)
