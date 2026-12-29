---
name: public-api
description: How to offer an API, webhooks, keys, documentation and SDKs that other developers can trust for years. Use when customers or partners connect to the product.
---

# Offering an API to others

Read `omni-api-design`. From the first outside user every change can break somebody. So offer little, and keep it.

## User decides

Who may use it, price, limits, support, how long old versions live.

## Contract

- Written as OpenAPI, from which documentation, tests and SDKs are made. A check in the pipeline stops breaking changes.
- One style for names, dates (ISO with zone), money, paging (cursor), errors. Errors have a fixed code, a sentence for people, the field, and a request id.
- **Allowed later:** new optional fields, new addresses, new events. **Breaking:** remove or rename, new required field, other meaning, stricter checks, new value in a list that people handle fully. Say in the documentation that unknown fields must be ignored.
- Breaking changes: new version, guide, at least 6 to 12 months, warning in a header (`Deprecation`, `Sunset`), mail to those who still use it (you can see it in the logs).

## Keys

Readable start with kind (`nw_live_`), so leak scanners find them. Shown once, saved as a hash. Several at once, so they can be changed without a stop. Rights for each key, last use, end date. Never in the address. OAuth when apps act for other people.

## Limits

By key, with answers 429 and `Retry-After`, and headers with the rest. Limits for size, page length and duration too. See `omni-rate-limits`.

## Webhooks to them

- Signed with time stamp (the Standard Webhooks format is a good base), id for each event, several tries over a day or more, then off with a mail.
- Their address is foreign input: no internal addresses, checked again at sending, no redirects, short time limit.
- A page where they see tries, answers and can send again.

## Documentation

First success in five minutes with a copyable example. Then each task, each error, limits, changes by date. Test keys and test data that never touch real things. Examples run as tests, so they never lie.

## Check

A person who does not know the product uses only the documentation: how long to the first success? Old SDK against the new server.
