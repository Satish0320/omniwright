---
name: database
description: How to design schemas, write safe migrations and fix slow queries without losing data. Use for any change to stored data, together with the pack for the database.
---

# Database

## Design

- Start from the questions the application asks and the facts it must never get wrong.
- One fact in one place. Copy it only for measured speed, and say who keeps the copy correct.
- Let the database refuse bad data: primary key, foreign key, not null, unique, check.
- Exact types: money as exact decimal or whole smallest units, time with time zone, no numbers stored as text.
- Decide per relation what happens on delete. Do not leave it to chance.
- Think about history: orders keep the price and address of that day.
- Separate customers' data (tenants) in every table and every query, and test that it holds.
- Mark personal data, and decide how it is exported, corrected and deleted.

## Migrations

1. Write each change as a migration in the project's tool. Never change a schema by hand.
2. Never edit a migration that already ran somewhere else. Add a new one.
3. Try it forwards and backwards on a copy with realistic size.
4. Some changes can not be reversed (dropping, shortening). Say so, and require a backup and the user's permission.

**On a live system use steps**, because old and new code run at the same time:

1. Add the new column or table, optional.
2. Release code that writes both.
3. Fill old rows in small groups.
4. Check, then release code that reads the new one.
5. Make it required. Remove the old one in a later release.

Building an index or adding a rule can lock a large table. Use the database's way to do it without locking.

## Slow queries

Measure, look at the query plan, change one thing, measure again. Usual causes: missing index on a filter or join, a function around an indexed column, a query inside a loop, reading all columns or rows, deep page numbers.

An index helps reading and slows writing. In a combined index, columns compared with "equals" come first, then the range or sort column. Remove unused ones carefully.

## Safety

- Always pass values as parameters. Never build a query from text.
- The application's user has only the rights it needs.
- Never connect to a live database during development. Never copy real personal data to a test system.
- A backup counts only after someone restored it.

## Check

- [ ] The database itself refuses wrong data, and a test shows it.
- [ ] The migration ran forwards and backwards on a copy.
- [ ] Old code still works after the migration.
- [ ] New queries were looked at with realistic amounts of data.
