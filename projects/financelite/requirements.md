# FinanceLite Requirements

## Accounts

- Registration accepts a nonblank, unique username and a nonempty password.
- Authentication succeeds only for a registered username with the correct password.
- Store only a secure, salted password hash and the parameters needed to verify it. Keep raw passwords out of stored account records and output.

## Transactions

- A transaction records a unique ID, owner, income or expense type, strictly positive finite decimal amount, currency, calendar date, and optional description.
- Transaction IDs are unique across the entire ledger. Reject duplicate IDs without changing stored transactions.
- Retrieve and list transactions only for their owner. Only the owner may update an existing transaction. Reject unauthorized updates without changing stored data.
- Updates may change the amount and description. Apply the same amount validation used at registration.
- A date range includes both the start and end dates. A single-day range includes records from that day. Reject ranges with the start after the end.

## Financial analytics

- Calculate income and expense totals separately for each currency. Include only records in the requested currency and use zero totals when no records match.
- Calculate balance as total income minus total expenses for the requested currency.
- Calculate savings rate as balance divided by total income for the requested currency. Return `None` to represent an undefined savings rate when total income is zero.

## Runtime

- Use only Python standard-library modules and in-memory storage. The caller supplies the authenticated username for ledger operations and owner-scoped records for analytics.
- The demonstration uses fictional data and runs locally from the command line.
