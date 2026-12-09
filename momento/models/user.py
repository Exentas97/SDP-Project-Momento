"""User model. The password hash and salt are kept private (encapsulation)."""
import hashlib
import hmac
import os

ITERATIONS = 120_000


class User:
    def __init__(self, id, username, full_name, password_hash, salt, theme="light", created_at=None):
        self.id = id
        self.username = username
        self.full_name = full_name or ""
        self.theme = theme or "light"
        self.created_at = created_at
        self._password_hash = password_hash
        self._salt = salt

    # ----- password handling -----
    @staticmethod
    def new_salt():
        return os.urandom(16).hex()

    @staticmethod
    def hash_password(password, salt):
        digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), bytes.fromhex(salt), ITERATIONS)
        return digest.hex()

    def check_password(self, password):
        return hmac.compare_digest(self.hash_password(password, self._salt), self._password_hash)

    @property
    def password_hash(self):
        return self._password_hash

    @property
    def salt(self):
        return self._salt

    @property
    def first_name(self):
        return self.full_name.split()[0] if self.full_name.strip() else self.username

    @property
    def initials(self):
        parts = self.full_name.split() or [self.username]
        return "".join(p[0] for p in parts[:2]).upper()

    @classmethod
    def from_row(cls, row):
        return cls(row["id"], row["username"], row["full_name"], row["password_hash"],
                   row["salt"], row["theme"], row["created_at"])
