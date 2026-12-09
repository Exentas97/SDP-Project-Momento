"""Abstract base class for all repositories (abstraction)."""
from abc import ABC, abstractmethod


class BaseRepository(ABC):
    def __init__(self, db):
        self._db = db

    @abstractmethod
    def get(self, item_id):
        """Return one item by id, or None."""

    @abstractmethod
    def add(self, item):
        """Insert an item and return its new id."""

    @abstractmethod
    def update(self, item):
        """Save changes to an existing item."""

    @abstractmethod
    def delete(self, item_id):
        """Remove an item by id."""
