"""Normalize and validate transaction inputs."""
from decimal import Decimal, InvalidOperation


def parse_amount(value) -> Decimal:
    try:
        amount = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError("Amount must be a decimal number") from exc
    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be finite and positive")
    return amount


def normalize_currency(currency: str) -> str:
    code = currency.strip().upper()
    if len(code) != 3 or not code.isascii() or not code.isalpha():
        raise ValueError("Currency must be a three-letter code")
    return code
