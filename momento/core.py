"""Builds the database, repositories and services in one place (composition).

The GUI, the seed script and the tests all use this, so they share one setup.
"""
from pathlib import Path

from momento import config
from momento.database import Database
from momento.repositories import MemoryRepository, UserRepository
from momento.services import AuthService, MemoryService


class MomentoCore:
    def __init__(self, data_dir=config.DATA_DIR, db_path=None):
        self.data_dir = Path(data_dir)
        self.db = Database(db_path or self.data_dir / "momento.db")
        self.users = UserRepository(self.db)
        self.memories = MemoryRepository(self.db)
        self.auth = AuthService(self.users)
        self.memory_service = MemoryService(self.memories)

    def close(self):
        self.db.close()
