"""SQLite-based schema caching."""
import sqlite3
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Optional

DEFAULT_DB_PATH = Path.home() / ".api-adapter" / "cache.db"


class SchemaCache:
    """Persistent schema cache using SQLite."""

    def __init__(self, db_path: str | Path | None = None) -> None:
        self.db_path = Path(db_path) if db_path else DEFAULT_DB_PATH
        self._conn: sqlite3.Connection | None = None

    def __enter__(self) -> "SchemaCache":
        self.connect()
        return self

    def __exit__(self, *args) -> None:
        self.close()

    def connect(self) -> None:
        """Open connection and initialize schema."""
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(str(self.db_path))
        self._conn.row_factory = sqlite3.Row
        self._init_schema()

    def close(self) -> None:
        """Commit and close connection."""
        if self._conn:
            self._conn.commit()
            self._conn.close()
            self._conn = None

    def _init_schema(self) -> None:
        """Create tables if they don't exist."""
        if not self._conn:
            raise RuntimeError("Not connected to database")

        cursor = self._conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS schema_snapshots (
                id          INTEGER PRIMARY KEY AUTOINCREMENT,
                base_url    TEXT NOT NULL,
                captured_at TEXT NOT NULL,
                schema_json TEXT NOT NULL
            )
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_snapshots_url
            ON schema_snapshots(base_url)
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS drift_events (
                id              INTEGER PRIMARY KEY AUTOINCREMENT,
                base_url        TEXT NOT NULL,
                detected_at     TEXT NOT NULL,
                old_snapshot_id INTEGER NOT NULL REFERENCES schema_snapshots(id),
                new_snapshot_id INTEGER NOT NULL REFERENCES schema_snapshots(id),
                similarity      REAL NOT NULL,
                diff_json       TEXT NOT NULL
            )
        """)

        self._conn.commit()

    def save_snapshot(self, base_url: str, schema: Dict[str, Any]) -> int:
        """Save schema snapshot and return row id."""
        if not self._conn:
            raise RuntimeError("Not connected to database")

        cursor = self._conn.cursor()
        now = datetime.now(timezone.utc).isoformat()
        schema_json = json.dumps(schema, default=str)

        cursor.execute(
            "INSERT INTO schema_snapshots (base_url, captured_at, schema_json) VALUES (?, ?, ?)",
            (base_url, now, schema_json)
        )
        self._conn.commit()
        return cursor.lastrowid

    def latest_snapshot(self, base_url: str) -> Optional[Dict[str, Any]]:
        """Get most recent snapshot for base_url."""
        if not self._conn:
            raise RuntimeError("Not connected to database")

        cursor = self._conn.cursor()
        cursor.execute(
            "SELECT schema_json FROM schema_snapshots WHERE base_url=? ORDER BY captured_at DESC LIMIT 1",
            (base_url,)
        )
        row = cursor.fetchone()
        if row:
            return json.loads(row[0])
        return None

    def all_snapshots(self, base_url: str) -> list[Dict[str, Any]]:
        """Get all snapshots for base_url ordered by captured_at DESC."""
        if not self._conn:
            raise RuntimeError("Not connected to database")

        cursor = self._conn.cursor()
        cursor.execute(
            "SELECT schema_json FROM schema_snapshots WHERE base_url=? ORDER BY captured_at DESC",
            (base_url,)
        )
        return [json.loads(row[0]) for row in cursor.fetchall()]

    def save_drift_event(
        self,
        base_url: str,
        old_id: int,
        new_id: int,
        similarity: float,
        diff: Dict[str, Any],
    ) -> int:
        """Save drift event and return row id."""
        if not self._conn:
            raise RuntimeError("Not connected to database")

        cursor = self._conn.cursor()
        now = datetime.now(timezone.utc).isoformat()
        diff_json = json.dumps(diff, default=str)

        cursor.execute(
            "INSERT INTO drift_events (base_url, detected_at, old_snapshot_id, new_snapshot_id, similarity, diff_json) "
            "VALUES (?, ?, ?, ?, ?, ?)",
            (base_url, now, old_id, new_id, similarity, diff_json)
        )
        self._conn.commit()
        return cursor.lastrowid

    def drift_history(self, base_url: str) -> list[Dict[str, Any]]:
        """Get all drift events for base_url ordered by detected_at DESC."""
        if not self._conn:
            raise RuntimeError("Not connected to database")

        cursor = self._conn.cursor()
        cursor.execute(
            "SELECT id, detected_at, similarity, diff_json FROM drift_events WHERE base_url=? ORDER BY detected_at DESC",
            (base_url,)
        )
        results = []
        for row in cursor.fetchall():
            results.append({
                "id": row[0],
                "detected_at": row[1],
                "similarity": row[2],
                "diff": json.loads(row[3])
            })
        return results
