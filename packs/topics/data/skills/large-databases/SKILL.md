---
name: large-databases
description: How to handle very large or busy databases: finding the real limit, indexes, partitions, read copies, archives and sharding, in safe order. Use when tables have many millions of rows or the database is the bottleneck.
---

# Large databases

## Order of steps

Go down only when the step above is done and measured.

1. **Find the real cost:** the queries with the most total time (`pg_stat_statements` or the slow log), not the slowest single one. Read the plan of the top five.
2. **Queries and indexes:** missing index, too many rows, 1 + N queries, `OFFSET` 100000, counting everything for a page number. Remove unused indexes: each slows writing.
3. **Connections:** a pool (PgBouncer or the platform's). Hundreds of connections make it slower.
4. **Long transactions and locks:** find who waits for whom.
5. **Bigger machine:** often cheaper than a month of work. Working data should fit in memory.
6. **Saved results** for things read often.
7. **Move out** old, large or different data: archive, files to storage, logs and events to a fitting system.
8. **Partitions** by time or customer: when old data is dropped, or tables are over some hundred million rows and queries always carry that key. Otherwise it gets slower.
9. **Read copies:** they lag. After saving, a person must see the own change: read from the main one for a moment.
10. **Sharding:** last. The key is nearly impossible to change, queries over all parts are hard. First look at systems that do it (Citus, Vitess, Spanner, CockroachDB). The user decides with cost.

## Changing large tables

Small steps, each safe alone: add column without heavy work, write both, fill in portions of 1,000 to 10,000 with pauses, compare, switch reading, remove later. Indexes without lock (`CONCURRENTLY`, online DDL). Set `lock_timeout`, or one change stops everything behind it. Try the duration on a copy of real size. See `omni-database`.

## Deleting much

In portions, or drop a partition. The file does not become smaller at once. Backups grow with the data: measure how long a **restore** takes. That is the real time you are down.

## Early signs

Growth by table and month, date when the disk is full, id column near its limit (2.1 billion for `integer`: this has stopped many companies), oldest transaction, lag of copies.

## Check

Same queries, same data, before and after, with parallel load. Not on the live system.
