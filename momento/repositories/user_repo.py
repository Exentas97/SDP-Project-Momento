from momento.models import User
from momento.repositories.base import BaseRepository


class UserRepository(BaseRepository):
    def get(self, user_id):
        row = self._db.fetch_one("SELECT * FROM users WHERE id = ?", (user_id,))
        return User.from_row(row) if row else None

    def find_by_username(self, username):
        row = self._db.fetch_one("SELECT * FROM users WHERE username = ? COLLATE NOCASE", (username,))
        return User.from_row(row) if row else None

    def add(self, user):
        cursor = self._db.execute(
            "INSERT INTO users (username, full_name, password_hash, salt, theme) VALUES (?, ?, ?, ?, ?)",
            (user.username, user.full_name, user.password_hash, user.salt, user.theme),
        )
        user.id = cursor.lastrowid
        return user.id

    def update(self, user):
        self._db.execute(
            "UPDATE users SET username = ?, full_name = ?, theme = ? WHERE id = ?",
            (user.username, user.full_name, user.theme, user.id),
        )

    def delete(self, user_id):
        self._db.execute("DELETE FROM users WHERE id = ?", (user_id,))
