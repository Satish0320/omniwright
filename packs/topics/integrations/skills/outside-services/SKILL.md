---
name: outside-services
description: How to connect other companies' services reliably: choosing, keys, limits, failures, webhooks, syncing and leaving again. Use for CRM, accounting, shipping, ERP, calendars and any outside API.
---

# Connecting outside services

## Before code

1. Read the official documentation of the current version, its limits, prices and test system. Do not write calls from memory.
2. The user decides about the service, cost, data that leaves the house (contract for personal data), and owns the account.
3. Ask: what happens in **our** product when it is down for an hour? Wait, use the last value, or stop. That is the user's decision too.

## Build

- One module for each service. The rest of the code knows only our words (`createShipment`), not theirs. Then it can be changed and tested.
- Keys in the secret store, separate for test and live, least rights, with a plan to change them.
- Time limit on every call, usually 5 to 10 seconds. Never inside an open database transaction.
- Try again only when it can help: network errors, 429, 5xx, with growing random pauses, `Retry-After`, a maximum. Things that change something need an idempotency key, or ask first whether it already happened.
- Stop calling for a while when most calls fail.
- Check their answers like any input. Fields are missing one day.
- Log their request id, duration and result. No keys or personal data.
- Read their limits. Load lists page by page. Save what may be saved.

## Webhooks from them

Check the signature with the raw body and the time, answer 200 within seconds, work in a queue, id only once, wrong order is normal: load the current state. They stop after some failed tries, so also ask for missing changes every night.

## Keeping two systems equal

Decide for **each field** which system is right. Save the other system's id. Remember what you wrote yourself, or changes run in a circle for ever. First full comparison as a report without changing anything, shown to the user. Deleting is the most dangerous part.

## Login at the service (OAuth)

Only needed rights, `state` and PKCE, tokens saved encrypted, renewal by one process at a time, "please connect again" when it was taken back.

## Check

Their test system. Then slow, 429, 500, broken answer, double webhook, expired key. A daily small real call shows that it still works.
