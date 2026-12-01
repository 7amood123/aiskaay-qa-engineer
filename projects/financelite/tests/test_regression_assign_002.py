"""Verification of FinanceLite fixes approved in ASSIGN-002."""

import unittest
from contextlib import redirect_stdout
from datetime import date
from decimal import Decimal
from hashlib import pbkdf2_hmac
from io import StringIO
from unittest.mock import patch

from app.analytics import balance, savings_rate
from app.auth import UserStore
from app.transactions import TransactionStore
from main import main


class PasswordStorageTests(unittest.TestCase):
    def test_account_records_store_distinct_salted_password_derivations(self):
        accounts = UserStore()
        password = "fictional-regression-passphrase"
        usernames = ("fixture-a", "fixture-b")
        for username in usernames:
            accounts.register(username, password)

        salts = set()
        digests = set()
        for username in usernames:
            salt, iterations, digest = accounts._users[username]
            self.assertIsInstance(salt, bytes)
            self.assertGreaterEqual(len(salt), 16)
            self.assertGreaterEqual(iterations, 600_000)
            self.assertIsInstance(digest, bytes)
            self.assertEqual(len(digest), 32)
            expected = pbkdf2_hmac("sha256", password.encode("utf-8"), salt, iterations)
            self.assertTrue(digest == expected, "Stored digest must match the salted KDF")
            self.assertTrue(accounts.authenticate(username, password))
            self.assertFalse(accounts.authenticate(username, "incorrect-fixture"))
            salts.add(salt)
            digests.add(digest)

        self.assertEqual(len(salts), len(usernames))
        self.assertEqual(len(digests), len(usernames))


class LedgerRegressionTests(unittest.TestCase):
    def setUp(self):
        self.ledger = TransactionStore()
        self.day = date(2026, 9, 5)
        self.original = self.ledger.register(
            "fixture-1", "owner", "expense", "4", "USD", self.day, "Original"
        )

    def test_only_owner_can_update_and_denial_preserves_record(self):
        with self.assertRaises(KeyError):
            self.ledger.update("other", "fixture-1", amount="5", description="Changed")
        self.assertEqual(self.ledger.list_for_user("owner"), [self.original])
        self.assertEqual(self.ledger.list_for_user("other"), [])

        updated = self.ledger.update("owner", "fixture-1", amount="5", description="Changed")
        self.assertEqual((updated.amount, updated.description), (Decimal("5"), "Changed"))
        self.assertEqual(self.ledger.get("owner", "fixture-1"), updated)

    def test_same_owner_duplicate_is_rejected_without_mutation(self):
        with self.assertRaises(ValueError):
            self.ledger.register("fixture-1", "owner", "income", "8", "EUR", self.day)
        self.assertEqual(self.ledger.list_for_user("owner"), [self.original])


class AnalyticsRegressionTests(unittest.TestCase):
    def test_derived_metrics_use_only_the_requested_currency(self):
        ledger = TransactionStore()
        day = date(2026, 9, 5)
        ledger.register("usd-income", "owner", "income", "10", "USD", day)
        ledger.register("usd-expense", "owner", "expense", "4", "USD", day)
        ledger.register("eur-income", "owner", "income", "12", "EUR", day)
        ledger.register("eur-expense", "owner", "expense", "3", "EUR", day)
        records = ledger.list_for_user("owner")

        for currency, net, rate in (("usd", "6", "0.6"), ("EUR", "9", "0.75")):
            with self.subTest(currency=currency):
                self.assertEqual(balance(iter(records), currency), Decimal(net))
                self.assertEqual(savings_rate(iter(records), currency), Decimal(rate))
        self.assertIsNone(savings_rate(records, "JPY"))

    def test_expense_only_balance_is_negative(self):
        ledger = TransactionStore()
        expense = ledger.register("expense", "owner", "expense", "4", "USD", date(2026, 9, 5))
        self.assertEqual(balance([expense], "USD"), Decimal("-4"))

    def test_demo_displays_undefined_savings_rate(self):
        output = StringIO()
        with patch("main.savings_rate", return_value=None), redirect_stdout(output):
            main()
        self.assertIn("Savings rate: N/A", output.getvalue().splitlines())
