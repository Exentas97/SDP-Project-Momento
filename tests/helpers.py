import shutil
import tempfile
import unittest
from pathlib import Path

from momento.core import MomentoCore


class CoreTestCase(unittest.TestCase):
    """Every test gets its own empty data folder, so real data is never touched."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.core = MomentoCore(self.tmp / "data")
        self.user = self.core.auth.register("Test User", "tester", "secret1", "secret1")

    def tearDown(self):
        self.core.close()
        shutil.rmtree(self.tmp, ignore_errors=True)

    def add_memory(self, title="A day", when="2025-05-01", **extra):
        data = {"title": title, "memory_date": when, "description": "", "location": ""}
        data.update(extra)
        return self.core.memory_service.create_memory(self.user.id, data)
