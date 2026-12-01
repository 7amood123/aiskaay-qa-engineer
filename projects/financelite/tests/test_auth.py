import unittest

from app.auth import UserStore


class UserStoreTests(unittest.TestCase):
    def setUp(self):
        self.accounts = UserStore()

    def test_register_returns_username(self):
        self.assertEqual(self.accounts.register("mira-demo", "fictional-passphrase"), "mira-demo")

    def test_authenticate_registered_user(self):
        self.accounts.register("mira-demo", "fictional-passphrase")
        self.assertTrue(self.accounts.authenticate("mira-demo", "fictional-passphrase"))

    def test_authenticate_wrong_password(self):
        self.accounts.register("mira-demo", "fictional-passphrase")
        self.assertFalse(self.accounts.authenticate("mira-demo", "different-demo-passphrase"))
