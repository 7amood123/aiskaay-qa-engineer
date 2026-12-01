"""Run a local FinanceLite demonstration with fictional data."""
from datetime import date

from app.analytics import balance, currency_summary, filter_by_date, savings_rate
from app.auth import UserStore
from app.transactions import TransactionStore


def main():
    accounts = UserStore()
    user = accounts.register("mira-demo", "sample-passphrase-for-demo")
    if not accounts.authenticate(user, "sample-passphrase-for-demo"):
        raise RuntimeError("Demo sign-in failed")

    ledger = TransactionStore()
    ledger.register("ML-001", user, "income", "2450.00", "USD", date(2026, 9, 2), "Freelance invoice")
    ledger.register("ML-002", user, "expense", "82.40", "USD", date(2026, 9, 5), "Groceries")
    ledger.update(user, "ML-002", description="Weekly groceries")

    records = filter_by_date(ledger.list_for_user(user), date(2026, 9, 1), date(2026, 9, 30))
    summary = currency_summary(records, "USD")
    print(f"{user}: {len(records)} September transactions")
    print(f"Income: USD {summary['income']:.2f} | Expenses: USD {summary['expenses']:.2f}")
    print(f"Balance: USD {balance(records, 'USD'):.2f}")
    rate = savings_rate(records, "USD")
    rate_display = "N/A" if rate is None else f"{rate:.1%}"
    print(f"Savings rate: {rate_display}")


if __name__ == "__main__":
    main()
