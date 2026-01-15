from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Dict, List

from .db import get_connection

_TABLES = ["sessions", "goals", "topics", "books"]


def export_to_csv(directory: str) -> None:
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)
    with get_connection() as conn:
        for table in _TABLES:
            rows = conn.execute(f"SELECT * FROM {table}").fetchall()
            csv_path = path / f"{table}.csv"
            with csv_path.open("w", encoding="utf-8", newline="") as handle:
                if not rows:
                    handle.write("")
                    continue
                writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
                writer.writeheader()
                for row in rows:
                    writer.writerow(dict(row))


def export_to_json(path: str) -> None:
    export_path = Path(path)
    data: Dict[str, List[dict]] = {}
    with get_connection() as conn:
        for table in _TABLES:
            rows = conn.execute(f"SELECT * FROM {table}").fetchall()
            data[table] = [dict(row) for row in rows]
    export_path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def import_from_json(path: str) -> None:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    with get_connection() as conn:
        for table in _TABLES:
            rows = data.get(table, [])
            if not rows:
                continue
            columns = [col for col in rows[0].keys() if col != "id"]
            placeholders = ",".join("?" for _ in columns)
            sql = f"INSERT INTO {table} ({','.join(columns)}) VALUES ({placeholders})"
            values = [tuple(row.get(col) for col in columns) for row in rows]
            conn.executemany(sql, values)
        conn.commit()
