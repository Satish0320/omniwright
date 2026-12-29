---
name: ecommerce
description: What online shops need: prices, stock, checkout, orders, taxes, returns and search. Use for shops, marketplaces and bookings.
---

# Online shops and marketplaces

**This page is preparation, not legal advice.** It names where to look and what is usually needed. It does not contain the rules. Look up the present version at the official source, and let the user and a qualified person confirm. Use skill `omni-compliance` for the steps.

## Ask the user

Which countries and currencies? Own stock, or sellers on a marketplace? Which ways to pay and deliver? Who decides taxes, returns, discounts and invoices? Is there an existing shop system, and must old orders and addresses of pages survive?

First check whether a ready shop system is enough. It is often cheaper and safer. That is the user's decision.

## Rules that surprise people

Prices with or without tax, old price next to an offer, right to return, delivery promise, invoices with exact numbers, consent for marketing and cookies, accessibility, reviews that must be real. Look up each target country. Use a tax service or an accountant, never a guess.

## Orders

- An order keeps a **copy** of names, prices, taxes and address of that moment.
- Calculate everything again on the server at checkout. Tell the customer when a price or stock changed.
- Clear states: placed, paid, packed, sent, delivered, cancelled, returned. Each change is recorded.
- Discounts: may they be combined, in which order, before or after tax, once per person? Ask, with a worked example.

## Stock

Two people buy the last one at the same time. Decide when it is reserved, for how long, and what happens after a failed payment. Change stock in one atomic step.

## Checkout

- Buying without an account, few fields, total cost shown early.
- Payment follows pack `banking-payments`: provider's form, webhook is the truth, a repeat charges once.
- No hidden costs and no pre-ticked extras.

## Being found

Each product has one address, a title, structured data and quick pictures. When moving an old shop, redirect every old address and check it.

## Test

Last item for two buyers, coupon used twice, return of part of an order with a discount, payment that succeeds after the customer closed the page, very long names, foreign addresses, and a sale day with many visitors.
