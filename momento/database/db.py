"""The Database class wraps the SQLite connection (encapsulation)."""
import sqlite3
from pathlib import Path

from momento import config


class Database:
    def __init__(self, path=config.DB_PATH, schema_path=config.SCHEMA_PATH):
        self._path = str(path)
        self._schema_path = Path(schema_path)
        if self._path != ":memory:":
            Path(self._path).parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(self._path)
        self._conn.row_factory = sqlite3.Row
        self._conn.execute("PRAGMA foreign_keys = ON")
        self.init_schema()

    @property
    def path(self):
        return self._path

    def init_schema(self):
        self._conn.executescript(self._schema_path.read_text(encoding="utf-8"))
        self._conn.commit()

    def execute(self, sql, params=()):
        """Run an INSERT/UPDATE/DELETE and save it. Returns the cursor."""
        cursor = self._conn.execute(sql, params)
        self._conn.commit()
        return cursor

    def fetch_one(self, sql, params=()):
        return self._conn.execute(sql, params).fetchone()

    def fetch_all(self, sql, params=()):
        return self._conn.execute(sql, params).fetchall()

    def close(self):
        if self._conn is not None:
            self._conn.close()
            self._conn = None
