---
name: microservices
description: How to decide between one application and several services, cut borders well, and handle calls, data and failures between them. Use when someone wants to split a system or already has many services.
---

# One application or many services

## Honest advice

Start with **one well-ordered application** (modules with clear borders, one database). Splitting costs: network errors, several releases, tracing, no common transaction, more servers and people. It pays when several teams block each other, when one part needs a very different size, safety or technology, and there are people to run it. "Netflix does it" is no reason. The user decides after seeing cost and gain.

## Good borders

Along the business (orders, stock, billing), not along technology (one service for the database). Signs of a wrong cut: every change touches three services, long chains of calls, a shared database.

- Each service owns its data. Others ask it or get events. Nobody reads its tables.
- Names mean something else in each area, and that is fine.

## Splitting an old application

1. Make the module clean **inside** the application first. No other code touches its tables.
2. Measure and write tests at the border.
3. Put a switch in front, move one function, compare old and new answers in silence, then move visitors in steps.
4. Remove the old part. Then the next.

Never rebuild everything beside it for a year.

## Between services

- Prefer events for "something happened". Direct calls for "I need it now".
- Each call: time limit, few retries at **one** level only (retries multiply), stop calling a broken service, sensible answer without it.
- Contracts with tests from both sides. Changes that work with old and new.
- A business step over several services: a saga with an undo for each step, state saved, visible to people. No distributed transactions.
- Rights are checked in each service. The internal network is not trusted.
- One request id through everything (`omni-observability`).

## Data in several places

It is equal a moment later, not at once. The user must accept where: "New name appears after a few seconds". Nightly comparison, a way to rebuild a copy.

## Check

Switch off each service once in the test system: what do people see? Release them in any order. Slow answer instead of none.
