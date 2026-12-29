---
name: subscriptions
description: How to build plans, trials, upgrades, failed payments, cancelling, limits by plan and invoices. Use for software sold by month, memberships and anything that repeats.
---

# Subscriptions

Read `omni-payments` first. Let the provider run the repeating charges, taxes and invoices. You keep a copy of the state.

## User decides

Plans, prices for each country, month and year, trial with or without card, what happens at upgrade and downgrade, unused time, grace days after a failed payment, what stays after the end, price changes for old customers. Write it as a table and get it approved. Most bugs here are missing decisions.

## Data

```
subscriptions(team_id, provider_id, plan, state, current_period_end, cancel_at_period_end)
```

- Changed **only** by webhooks and by asking the provider, never by the return page. Order is not guaranteed: on each event load the current state.
- Rights come from one place: `limit(team, "projects")` and `has(team, "export")`. No `if plan == "pro"` spread over the code. Plans change, and old customers keep old ones.
- Check on the server.

## Moments to build

| Moment | |
|---|---|
| Trial ends | Reminder before, clear price and date |
| Upgrade | At once, difference is calculated by the provider |
| Downgrade | At the end of the period. More used than allowed? Read only, never delete |
| Payment fails | Retries by the provider, mail with a link to change the card, grace days, then limited |
| Cancel | As easy as buying, by click, works until the end, confirmation. Many countries demand it |
| Comes back | Data still there for how long? |
| Card expired, bank asks again | Page to confirm |

## Usage-based

Count events with a unique id, send them to the provider, show people the current amount, warn at 80 percent, let them set a limit.

## Taxes and invoices

Tax depends on place and kind of customer. Use the provider's tax function or a seller of record. The tax adviser of the user confirms.

## Numbers

Monthly income, new, lost, failed payments. Define each one before showing it.

## Check

With the provider's test clocks: trial to paid, renewal, failed three times, upgrade in the middle, cancel and return, year change, two tabs.
