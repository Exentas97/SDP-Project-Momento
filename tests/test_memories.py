import unittest

from momento.services import ValidationError
from tests.helpers import CoreTestCase


class MemoryTests(CoreTestCase):
    def test_create_and_read(self):
        mid = self.add_memory("Beach", "2025-06-01", mood="happy", location="Coast", description="Sunset")
        mem = self.core.memories.get(mid)
        self.assertEqual((mem.title, mem.mood, mem.location, mem.description),
                         ("Beach", "happy", "Coast", "Sunset"))

    def test_title_required_and_date_checked(self):
        with self.assertRaises(ValidationError) as ctx:
            self.add_memory("  ", "2025-02-30")
        self.assertEqual(set(ctx.exception.errors), {"title", "memory_date"})

    def test_unknown_mood_rejected(self):
        with self.assertRaises(ValidationError):
            self.add_memory(mood="angry")

    def test_list_is_newest_first(self):
        self.add_memory("Old", "2020-01-01")
        self.add_memory("New", "2025-01-01")
        titles = [m.title for m in self.core.memories.list_for_user(self.user.id)]
        self.assertEqual(titles, ["New", "Old"])
        self.assertEqual(self.core.memories.count_for_user(self.user.id), 2)

    def test_other_users_memories_hidden(self):
        self.add_memory("Mine")
        other = self.core.auth.register("Other", "other", "secret1", "secret1")
        self.assertEqual(self.core.memories.list_for_user(other.id), [])

    def test_sql_injection_title_is_just_text(self):
        mid = self.add_memory("x'); DROP TABLE memories; --")
        self.assertEqual(self.core.memories.get(mid).title, "x'); DROP TABLE memories; --")


if __name__ == "__main__":
    unittest.main()
