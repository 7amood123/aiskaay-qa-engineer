"""Functional requirements checked during FinanceLite audit ASSIGN-001."""

import unittest
from datetime import date
from decimal import Decimal

from app.analytics import balance, currency_summary, filter_by_date, savings_rate
from app.auth import UserStore
from app.transactions import TransactionStore


class AccountRequirementsTests(unittest.TestCase):
    def test_registration_rejects_blank_username_and_empty_password(self):
        accounts = UserStore()
        for username, password in ((" ", "fixture-only"), ("audit-user", "")):
            with self.subTest(username=username):
                with self.assertRaises(ValueError):
                    accounts.register(username, password)

    def test_duplicate_account_is_rejected(self):
        accounts = UserStore()
        accounts.register("audit-user", "original-fixture")
        with self.assertRaises(ValueError):
            accounts.register("audit-user", "replacement-fixture")
        self.assertTrue(accounts.authenticate("audit-user", "original-fixture"))

    def test_unknown_account_cannot_authenticate(self):
        self.assertFalse(UserStore().authenticate("absent", "fixture-only"))


class LedgerRequirementsTests(unittest.TestCase):
    def setUp(self):
        self.ledger = TransactionStore()
        self.day = date(2026, 9, 5)
        self.original = self.ledger.register(
            "A-1", "owner-a", "expense", "4.00", "USD", self.day
        )

    def test_duplicate_id_across_ledger_is_rejected_without_mutation(self):
        with self.assertRaises(ValueError):
            self.ledger.register("A-1", "owner-b", "income", "3", "USD", self.day)
        self.assertEqual(self.ledger.list_for_user("owner-a"), [self.original])
        self.assertEqual(self.ledger.list_for_user("owner-b"), [])

    def test_registration_rejects_negative_amount(self):
        with self.assertRaises(ValueError):
            self.ledger.register("A-2", "owner-a", "expense", "-1", "USD", self.day)
        self.assertEqual(self.ledger.list_for_user("owner-a"), [self.original])

    def test_owner_update_rejects_negative_amount_without_mutation(self):
        with self.assertRaises(ValueError):
            self.ledger.update("owner-a", "A-1", amount="-1")
        self.assertEqual(self.ledger.get("owner-a", "A-1"), self.original)

    def test_invalid_amounts_are_rejected_at_both_entry_points(self):
        for amount in ("0", "NaN", "Infinity", "invalid"):
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    self.ledger.register("A-2", "owner-a", "expense", amount, "USD", self.day)
                with self.assertRaises(ValueError):
                    self.ledger.update("owner-a", "A-1", amount=amount)
                self.assertEqual(self.ledger.list_for_user("owner-a"), [self.original])

    def test_owner_can_update_amount_and_description(self):
        updated = self.ledger.update("owner-a", "A-1", amount="5.50", description="Train")
        self.assertEqual((updated.amount, updated.description), (Decimal("5.50"), "Train"))
        self.assertEqual(self.ledger.get("owner-a", "A-1"), updated)

    def test_registration_rejects_invalid_type_currency_and_date(self):
        for kind, currency, day in (
            ("transfer", "USD", self.day),
            ("expense", "US", self.day),
            ("expense", "USD", self.day.isoformat()),
        ):
            with self.subTest(kind=kind, currency=currency, day=day):
                with self.assertRaises(ValueError):
                    self.ledger.register("A-2", "owner-a", kind, "1", currency, day)
                self.assertEqual(self.ledger.list_for_user("owner-a"), [self.original])


class AnalyticsRequirementsTests(unittest.TestCase):
    def setUp(self):
        ledger = TransactionStore()
        self.start = date(2026, 9, 4)
        self.end = date(2026, 9, 5)
        self.income = ledger.register("A-1", "owner", "income", "10", "USD", self.start)
        self.expense = ledger.register("A-2", "owner", "expense", "4", "USD", self.end)
        ledger.register("A-3", "owner", "income", "7", "EUR", date(2026, 9, 6))
        ledger.register("A-4", "owner", "expense", "2", "EUR", date(2026, 9, 3))
        self.records = ledger.list_for_user("owner")

    def test_end_date_is_included(self):
        self.assertEqual(filter_by_date(self.records, self.start, self.end),
                         [self.income, self.expense])

    def test_single_day_range_includes_that_day(self):
        self.assertEqual(filter_by_date(self.records, self.end, self.end), [self.expense])

    def test_reversed_date_range_is_rejected(self):
        with self.assertRaises(ValueError):
            filter_by_date(self.records, self.end, self.start)

    def test_mixed_currency_totals_are_isolated(self):
        self.assertEqual(currency_summary(self.records, "USD"),
                         {"income": Decimal("10"), "expenses": Decimal("4")})

    def test_unmatched_currency_has_zero_totals(self):
        self.assertEqual(currency_summary(self.records, "JPY"),
                         {"income": Decimal(0), "expenses": Decimal(0)})

    def test_balance_subtracts_expenses(self):
        self.assertEqual(balance([self.income, self.expense], "USD"), Decimal("6"))

    def test_zero_income_savings_rate_is_undefined(self):
        for records in ([], [self.expense]):
            with self.subTest(record_count=len(records)):
                self.assertIsNone(savings_rate(records, "USD"))
