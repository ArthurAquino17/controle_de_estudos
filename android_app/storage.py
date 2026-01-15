from __future__ import annotations

import os
import sqlite3
from datetime import date, timedelta
from pathlib import Path
from typing import List, Tuple


def _db_path() -> Path:
    try:
        from kivy.app import App

        app = App.get_running_app()
        if app is not None:
            data_dir = Path(app.user_data_dir)
        else:
            data_dir = Path(os.path.expanduser("~/.local/share/controle_estudos_android"))
    except Exception:
        data_dir = Path(os.path.expanduser("~/.local/share/controle_estudos_android"))

    data_dir.mkdir(parents=True, exist_ok=True)
    return data_dir / "study_control_android.db"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(_db_path())
    conn.row_factory = sqlite3.Row
    _init_schema(conn)
    return conn


def _init_schema(conn: sqlite3.Connection) -> None:
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            topic TEXT NOT NULL,
            minutes INTEGER NOT NULL,
            session_date TEXT NOT NULL
        )
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            status TEXT NOT NULL,
            pages_total INTEGER,
            pages_read INTEGER,
            topic TEXT
        )
        """
    )
    conn.commit()


def add_session(topic: str, minutes: int, session_date: str | None = None) -> None:
    session_date = session_date or date.today().isoformat()
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO sessions (topic, minutes, session_date) VALUES (?, ?, ?)",
            (topic, minutes, session_date),
        )
        conn.commit()


def list_sessions(limit: int = 50) -> List[sqlite3.Row]:
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM sessions ORDER BY session_date DESC, id DESC LIMIT ?",
            (limit,),
        ).fetchall()


def total_minutes_today() -> int:
    today = date.today().isoformat()
    with get_connection() as conn:
        row = conn.execute(
            "SELECT COALESCE(SUM(minutes), 0) AS total FROM sessions WHERE session_date = ?",
            (today,),
        ).fetchone()
    return int(row["total"])


def total_minutes_last_days(days: int = 7) -> int:
    start = date.today() - timedelta(days=days - 1)
    with get_connection() as conn:
        row = conn.execute(
            "SELECT COALESCE(SUM(minutes), 0) AS total FROM sessions WHERE session_date >= ?",
            (start.isoformat(),),
        ).fetchone()
    return int(row["total"])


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


def add_book(
    title: str,
    author: str | None,
    status: str,
    pages_total: int | None,
    pages_read: int | None,
    topic: str | None,
) -> None:
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO books (title, author, status, pages_total, pages_read, topic)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (title, author, status, pages_total, pages_read, topic),
        )
        conn.commit()


def list_books(limit: int = 50) -> List[sqlite3.Row]:
    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM books ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()


def pages_read_by_topic() -> List[Tuple[str, int]]:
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
