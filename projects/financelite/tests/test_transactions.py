import unittest
from datetime import date
from decimal import Decimal

from app.transactions import TransactionStore


class TransactionStoreTests(unittest.TestCase):
    def setUp(self):
        self.ledger = TransactionStore()
        self.day = date(2026, 9, 5)

    def test_register_income(self):
        record = self.ledger.register("ML-001", "mira-demo", "income", "850.25", "usd", self.day)
        self.assertEqual((record.kind, record.amount, record.currency), ("income", Decimal("850.25"), "USD"))

    def test_retrieve_own_expense(self):
        expense = self.ledger.register("ML-002", "mira-demo", "expense", "21.40", "USD", self.day)
        self.assertEqual(self.ledger.get("mira-demo", "ML-002"), expense)

    def test_list_user_transactions(self):
        mine = self.ledger.register("ML-001", "mira-demo", "income", "850.25", "USD", self.day)
        self.ledger.register("OL-001", "oren-demo", "expense", "15.00", "USD", self.day)
        self.assertEqual(self.ledger.list_for_user("mira-demo"), [mine])

    def test_update_own_description(self):
        self.ledger.register("ML-002", "mira-demo", "expense", "21.40", "USD", self.day)
        self.ledger.update("mira-demo", "ML-002", description="Transit fares")
        self.assertEqual(self.ledger.get("mira-demo", "ML-002").description, "Transit fares")
