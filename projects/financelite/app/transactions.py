"""In-memory transaction records and owner-scoped retrieval."""
from dataclasses import dataclass, replace
from datetime import date
from decimal import Decimal

from .utils import normalize_currency, parse_amount


@dataclass(frozen=True)
class Transaction:
    transaction_id: str
    owner: str
    kind: str
    amount: Decimal
    currency: str
    occurred_on: date
    description: str = ""


class TransactionStore:
    def __init__(self):
        self._records = []

    def register(self, transaction_id, owner, kind, amount, currency,
                 occurred_on, description=""):
        if not transaction_id.strip() or not owner.strip():
            raise ValueError("Transaction ID and owner are required")
        if kind not in ("income", "expense"):
            raise ValueError("Kind must be income or expense")
        if type(occurred_on) is not date:
            raise ValueError("Transaction date must be a date")
        if any(record.transaction_id == transaction_id for record in self._records):
            raise ValueError("Transaction ID is already registered")
        record = Transaction(
            transaction_id, owner, kind, parse_amount(amount),
            normalize_currency(currency), occurred_on, description,
        )
        self._records.append(record)
        return record

    def get(self, requesting_user, transaction_id):
        for record in self._records:
            if record.owner == requesting_user and record.transaction_id == transaction_id:
                return record
        raise KeyError(transaction_id)

    def list_for_user(self, requesting_user):
        return [record for record in self._records if record.owner == requesting_user]

    def update(self, requesting_user, transaction_id, *, amount=None, description=None):
        if not requesting_user.strip():
            raise ValueError("Requesting user is required")
        for index, record in enumerate(self._records):
            if record.owner == requesting_user and record.transaction_id == transaction_id:
                updated = replace(
                    record,
                    amount=record.amount if amount is None else parse_amount(amount),
                    description=record.description if description is None else description,
                )
                self._records[index] = updated
                return updated
        raise KeyError(transaction_id)
