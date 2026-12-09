"""Business rules for memories: validation and saving."""
from datetime import datetime

from momento import config
from momento.models import Memory
from momento.services.errors import ValidationError

MAX_TITLE = 100


def parse_date(text):
    """Return the date as YYYY-MM-DD, or None if it is not a real date."""
    try:
        return datetime.strptime(text.strip(), config.DATE_FORMAT).date().isoformat()
    except ValueError:
        return None


class MemoryService:
    def __init__(self, memories):
        self._memories = memories

    @staticmethod
    def validate(data):
        errors = {}
        title = data.get("title", "").strip()
        if not title:
            errors["title"] = "Please give this memory a title."
        elif len(title) > MAX_TITLE:
            errors["title"] = f"Keep the title under {MAX_TITLE} characters."
        if not parse_date(data.get("memory_date", "")):
            errors["memory_date"] = "Use a real date as YYYY-MM-DD."
        mood = data.get("mood")
        if mood and mood not in config.MOODS:
            errors["mood"] = "Unknown mood."
        return errors

    def create_memory(self, user_id, data):
        errors = self.validate(data)
        if errors:
            raise ValidationError(errors)
        memory = Memory(
            user_id=user_id,
            title=data["title"].strip(),
            memory_date=parse_date(data["memory_date"]),
            description=data.get("description", "").strip(),
            mood=data.get("mood") or None,
            location=data.get("location", "").strip(),
        )
        return self._memories.add(memory)
