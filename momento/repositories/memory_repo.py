"""All SQL for memories."""
from momento.models import Memory
from momento.repositories.base import BaseRepository


class MemoryRepository(BaseRepository):
    def get(self, memory_id):
        row = self._db.fetch_one("SELECT * FROM memories WHERE id = ?", (memory_id,))
        return Memory.from_row(row) if row else None

    def add(self, memory):
        cursor = self._db.execute(
            """INSERT INTO memories (user_id, title, description, memory_date, mood, location)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (memory.user_id, memory.title, memory.description, memory.memory_date,
             memory.mood, memory.location),
        )
        memory.id = cursor.lastrowid
        return memory.id

    def update(self, memory):
        self._db.execute(
            """UPDATE memories SET title = ?, description = ?, memory_date = ?, mood = ?, location = ?,
                   updated_at = CURRENT_TIMESTAMP
               WHERE id = ?""",
            (memory.title, memory.description, memory.memory_date, memory.mood, memory.location, memory.id),
        )

    def delete(self, memory_id):
        self._db.execute("DELETE FROM memories WHERE id = ?", (memory_id,))

    def list_for_user(self, user_id):
        rows = self._db.fetch_all(
            "SELECT * FROM memories WHERE user_id = ? ORDER BY memory_date DESC, id DESC", (user_id,)
        )
        return [Memory.from_row(r) for r in rows]

    def count_for_user(self, user_id):
        return self._db.fetch_one("SELECT COUNT(*) AS n FROM memories WHERE user_id = ?", (user_id,))["n"]
