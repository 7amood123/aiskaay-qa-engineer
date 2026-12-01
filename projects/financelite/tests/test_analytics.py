import unittest
from datetime import date
from decimal import Decimal

from app.analytics import balance, currency_summary, filter_by_date, savings_rate
from app.transactions import TransactionStore


class AnalyticsTests(unittest.TestCase):
    def setUp(self):
        self.ledger = TransactionStore()
        self.ledger.register("ML-001", "mira-demo", "income", "1000.00", "USD", date(2026, 9, 2))
        self.ledger.register("ML-002", "mira-demo", "expense", "250.00", "USD", date(2026, 9, 5))
        self.records = self.ledger.list_for_user("mira-demo")

    def test_single_currency_summary(self):
        self.assertEqual(currency_summary(self.records, "USD"),
                         {"income": Decimal("1000.00"), "expenses": Decimal("250.00")})

    def test_income_only_balance(self):
        self.assertEqual(balance(self.records[:1], "USD"), Decimal("1000.00"))

    def test_filter_includes_start_and_interior_dates(self):
        self.assertEqual(filter_by_date(self.records, date(2026, 9, 2), date(2026, 9, 6)),
                         self.records)

    def test_savings_rate_with_income(self):
        self.assertEqual(savings_rate(self.records, "USD"), Decimal("0.75"))
