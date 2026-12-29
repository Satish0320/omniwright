---
name: analytics
description: How to measure what people do: questions first, a small event plan, consent, correct numbers and useful reports. Use before launch, when numbers are missing or nobody trusts them.
---

# Analytics

## Questions first

Ask the user: which three decisions would you make differently if you knew a number? Only events that answer them are built. Typical: where do visitors come from, where do they stop, do they come back, which feature is used.

## Event plan

Write it down and get it approved before code:

| Event | When exactly | Details | Answers |
|---|---|---|---|
| `signup_completed` | The server created the account | method, plan | How many finish? |
| `checkout_started` | First checkout page shown | value, currency | Where do they stop? |

- Names: thing and past action, small letters, one style. Never rename later without a note.
- Money and registrations are counted on the **server**. Browsers block scripts, and people reload.
- One id for a visitor, joined with the account after login.
- No e-mail, name, phone, address, search text or private page titles in events or addresses. Look for tokens in addresses too.

## Law and consent

Whether consent is needed depends on country, tool and settings. The user confirms it. Until then: nothing that is not strictly needed loads before "yes", "no" is as easy as "yes", the choice can be changed. Tools without cookies need less, but not always nothing. Put the tool in the privacy text.

## Tool

The user decides, with cost and place of data: Google Analytics, Plausible, Matomo, PostHog, or the own database. Search Console is free and needed anyway. One tool that is understood beats three.

## Correct numbers

- Test each event once in a test project: comes once, right details, with an ad blocker, after back and reload, in the app.
- Own staff, tests and bots are filtered.
- Compare with the database every month. A gap of 5 to 30 percent in browser tools is normal. Say it in the report.

## Report

One page: the few numbers, compared with the time before, one sentence for each what changed, and what to do. Small numbers move by chance, so do not explain every step.
