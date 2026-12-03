"""SQLite-backed research archive and job store."""

from __future__ import annotations
import json
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Optional

class Store:
    def __init__(self, root: Path):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)
        self.db = self.root / "cortex.db"
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db) as conn:
            conn.executescript("""
                CREATE TABLE IF NOT EXISTS runs (
                    id TEXT PRIMARY KEY,
                    status TEXT,
                    created REAL,
                    payload TEXT
                );
                CREATE TABLE IF NOT EXISTS checkpoints (
                    id TEXT PRIMARY KEY,
                    meta TEXT
                );
            """)

    def put_run(self, run_id: str, record: Dict[str, Any]):
        with sqlite3.connect(self.db) as conn:
            conn.execute(
                "INSERT OR REPLACE INTO runs (id, status, created, payload) VALUES (?, ?, ?, ?)",
                (run_id, record.get("status"), record.get("created"), json.dumps(record)),
            )

    def get_run(self, run_id: str) -> Optional[Dict]:
        with sqlite3.connect(self.db) as conn:
            row = conn.execute("SELECT payload FROM runs WHERE id = ?", (run_id,)).fetchone()
            return json.loads(row[0]) if row else None

    def put_checkpoint(self, meta: Dict):
        with sqlite3.connect(self.db) as conn:
            conn.execute(
                "INSERT OR REPLACE INTO checkpoints (id, meta) VALUES (?, ?)",
                (meta["id"], json.dumps(meta)),
            )
