---
name: architecture
description: How to choose structure and technology, compare options, plan for failure and record the decision. Use for new systems, large features and risky changes.
---

# Architecture

Choose the simplest thing that meets the need, and keep hard-to-change choices few.

## Find what drives the design

Write numbers where you can: users, requests at the busiest moment, amount of data and its growth, how fast it must answer, how long it may be down, what a lost record would cost, budget per month, who will maintain it.

If a number is unknown and changes the design, it is a question for the user.

## Good starting points

- One application with clear modules, one relational database. Split into services only when teams, load or safety truly require it.
- Boring, well supported technology that the user's team knows.
- Rented services for login, payments, email and file storage, when cost and rules allow.
- Work that takes longer than a moment goes to a background queue.
- Stateless servers, so a second one can be added.

## Compare options

For each serious choice, compare two or three options on: fit, cost now and later, speed to build, risk, how hard it is to change back, and what the team knows. Explain it in the user's terms. Technology that costs money or ties them to a supplier is their decision.

## Plan for failure

For each outside service and each part, answer: what does the user see when it is slow, down or answers twice? Set time limits, limited retries with growing pauses, and safe repeats. Decide which data must never be lost and how it is restored.

## Boundaries

- Each part owns its data. Others ask it, they do not read its tables.
- Business rules do not know about web pages or database libraries.
- Define the interface first, with one example of success and one of failure.
- Check access at the server, for every request.

## Record it

Write one page in `docs/decisions/` of the project: situation, options, choice, reason, consequences, when to look at it again. If the project has its own place or format, use that.

## Warning signs

Services that must be released together. Two places that both think they own the same data. A design that only works when nothing fails. A tool chosen because it is new. Building for a million users before the first hundred.
