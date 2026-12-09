import unittest

from momento.services import ValidationError
from tests.helpers import CoreTestCase


class AuthTests(CoreTestCase):
    def test_password_is_not_stored_as_plain_text(self):
        row = self.core.db.fetch_one("SELECT password_hash FROM users WHERE id = ?", (self.user.id,))
        self.assertNotEqual(row["password_hash"], "secret1")

    def test_login_with_right_password(self):
        self.assertEqual(self.core.auth.login("tester", "secret1").id, self.user.id)

    def test_login_ignores_username_case(self):
        self.assertEqual(self.core.auth.login("TESTER", "secret1").id, self.user.id)

    def test_login_with_wrong_password_fails(self):
        with self.assertRaises(ValidationError):
            self.core.auth.login("tester", "wrong")

    def test_duplicate_username_rejected(self):
        with self.assertRaises(ValidationError) as ctx:
            self.core.auth.register("Other", "Tester", "secret1", "secret1")
        self.assertIn("username", ctx.exception.errors)

    def test_register_validation(self):
        with self.assertRaises(ValidationError) as ctx:
            self.core.auth.register("", "a", "123", "456")
        self.assertEqual(set(ctx.exception.errors), {"full_name", "username", "password", "confirm"})


if __name__ == "__main__":
    unittest.main()
