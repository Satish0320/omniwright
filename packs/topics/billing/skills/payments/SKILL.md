---
name: payments
description: How to take payments safely with a provider: checkout, webhooks, states, refunds, local ways to pay and testing. Use for one-time payments, deposits and marketplaces.
---

# Taking payments

For wallets, ledgers or banking add the `banking-payments` pack. **Card data never touches your server or logs.** Use the provider's page or fields.

## User decides

Provider (Stripe, Adyen, PayPal, Razorpay in India, Mollie, Paddle or others that sell in their own name and handle taxes), ways to pay in their countries (cards, UPI, SEPA, Klarna, cash), who is the seller, currency, taxes, refund rules, fees. The account is theirs, opened by them. Keys go in the secret store, never in chat.

## Flow

1. The browser sends **what** is bought, never the price. The server calculates price, tax and delivery.
2. The server saves the order as `waiting`, and creates the payment with an idempotency key made from the order.
3. The person pays at the provider. Extra checks by the bank happen there.
4. **The webhook decides**, not the return page. People close the browser.
5. Webhook: check the signature with the raw body, save the event id (once only), look up the payment, compare amount and currency, change the state in one database transaction, answer 200 quickly.
6. The return page shows "we are checking" and reads your own state.

## States

`waiting, paid, failed, cancelled, partly refunded, refunded, disputed`. Allowed steps are written down. Webhooks come twice, late and in the wrong order. Some ways to pay take days (bank debit). Do not send goods before `paid`.

## Money

Whole numbers in the smallest unit with currency. Not every currency has two decimals (JPY 0, KWD 3). Never floating numbers.

## Refunds and disputes

Refund through the provider with a key against doubles, never more than was paid, only by people with that right, written down. Disputes have a deadline: tell a person.

## Compare each day

Provider's list against own orders. Differences go to a person. This finds what tests do not.

## Check

Only test mode and the provider's test cards. Success, refused, extra check, closed browser, double click, webhook twice and before the return, changed price in the browser, partial refund. The first live payment is made by the user, small, and given back.
