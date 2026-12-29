---
name: banking-payments
description: What software that moves or stores money needs: exact amounts, ledgers, safe repeats, approvals, audit logs and where to find the rules. Use for payments, wallets, lending, trading or banking.
---

# Banking, payments and fintech

**This page is preparation, not legal advice.** It names where to look and what is usually needed. It does not contain the rules. Look up the present version at the official source, and let the user and a qualified person confirm. Use skill `omni-compliance` for the steps.

## Ask the user

Which countries? Do we hold money, or does a licensed partner? Who may be a customer, and who checks their identity? Do card numbers ever touch our system? Who handles refunds, disputes and complaints?

## Where the rules are

| Topic | Official source |
|---|---|
| Card data (PCI DSS) | https://www.pcisecuritystandards.org |
| India | Reserve Bank of India, https://www.rbi.org.in |
| European Union | https://eur-lex.europa.eu (payment services, DORA, anti money laundering) |
| United States | Federal and state regulators. Ask a lawyer which ones apply |
| Transfers between banks | The rules of the scheme or partner bank |

## Money in code

- Exact decimals or whole smallest units, always with the currency. Not every currency has two decimals.
- Write rounding down as a rule, with examples, chosen by the user.
- **A ledger with two sides:** every movement has entries that add up to zero. Entries are never changed or deleted. Mistakes get a new correcting entry. A balance is the sum, or a copy that is checked against it.
- Every payment action has a unique key, so a repeat does nothing.
- Update balances with a lock or one atomic step. Test two withdrawals at the same moment.
- A payment has clear states, including "unknown". After a time-out ask the provider. Never simply send it again.

## Payments through a provider

- Use the provider's own form or page, so card numbers never reach our server or logs.
- The incoming webhook is the truth, not the page the customer returns to. Check its signature, expect repeats and wrong order.
- Compare our records with the provider's and the bank's every day, and give differences to a person.
- Calculate the price on the server.

## Control

- Two people for large payments, limit changes and corrections. No one approves their own.
- Second login step for customers and staff, and again for risky actions.
- Audit log of who, what, when, from where, before and after. Protected against change.
- Limits per day and customer, alerts for strange patterns, and a way to freeze.
- Keep records as long as the law demands, also when a customer leaves.

## Test

Double click, time-out, half refund, refund twice, wrong currency, closed account, end of day, daylight saving change, and a full comparison that finds one missing cent.
