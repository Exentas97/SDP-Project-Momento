"""Memory model: one moment with its story."""
from dataclasses import dataclass
from datetime import date


def format_short(iso):
    d = date.fromisoformat(iso)
    return f"{d.day} {d:%b %Y}"


def format_long(iso):
    d = date.fromisoformat(iso)
    return f"{d:%A}, {d.day} {d:%B %Y}"


@dataclass
class Memory:
    user_id: int
    title: str
    memory_date: str  # YYYY-MM-DD
    description: str = ""
    mood: str | None = None
    location: str = ""
    id: int | None = None
    created_at: str | None = None

    @property
    def date_obj(self):
        return date.fromisoformat(self.memory_date)

    @property
    def short_date(self):
        return format_short(self.memory_date)

    @property
    def long_date(self):
        return format_long(self.memory_date)

    @classmethod
    def from_row(cls, row):
        return cls(
            id=row["id"],
            user_id=row["user_id"],
            title=row["title"],
            memory_date=row["memory_date"],
            description=row["description"] or "",
            mood=row["mood"],
            location=row["location"] or "",
            created_at=row["created_at"],
        )
