"""Accounts: register and log in."""
import re

from momento.models import User
from momento.services.errors import ValidationError

USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,20}$")
MIN_PASSWORD = 6


class AuthService:
    def __init__(self, users):
        self._users = users

    def register(self, full_name, username, password, confirm):
        full_name, username = full_name.strip(), username.strip()
        errors = {}
        if not full_name:
            errors["full_name"] = "Please enter your name."
        if not USERNAME_RE.match(username):
            errors["username"] = "Use 3-20 letters, numbers or _."
        elif self._users.find_by_username(username):
            errors["username"] = "That username is already taken."
        if len(password) < MIN_PASSWORD:
            errors["password"] = f"Use at least {MIN_PASSWORD} characters."
        if password != confirm:
            errors["confirm"] = "Passwords do not match."
        if errors:
            raise ValidationError(errors)
        salt = User.new_salt()
        user = User(None, username, full_name, User.hash_password(password, salt), salt)
        self._users.add(user)
        return user

    def login(self, username, password):
        user = self._users.find_by_username(username.strip())
        if not user or not user.check_password(password):
            raise ValidationError({"password": "Wrong username or password."})
        return user
