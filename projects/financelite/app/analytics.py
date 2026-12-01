"""Financial calculations over a caller's transaction records."""
from decimal import Decimal

from .utils import normalize_currency


def filter_by_date(records, start, end):
    if start > end:
        raise ValueError("Start must be on or before end")
    return [record for record in records if start <= record.occurred_on <= end]


def currency_summary(records, currency):
    code = normalize_currency(currency)
    income = expenses = Decimal(0)
    for record in records:
        if record.currency == code:
            if record.kind == "income":
                income += record.amount
            elif record.kind == "expense":
                expenses += record.amount
    return {"income": income, "expenses": expenses}


def balance(records, currency):
    summary = currency_summary(records, currency)
    return summary["income"] - summary["expenses"]


def savings_rate(records, currency):
    summary = currency_summary(records, currency)
    income = summary["income"]
    if income == 0:
        return None
    return (income - summary["expenses"]) / income
