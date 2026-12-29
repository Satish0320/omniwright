---
name: mysql
description: Traps and good habits for MySQL and MariaDB: types, indexes, locking and schema changes. Use for work on these databases.
---

# MySQL and MariaDB

Official: https://dev.mysql.com/doc and https://mariadb.com/kb. They differ more with each version, so check which one it is: `select version()`.

## Design

- InnoDB tables, `utf8mb4` text. The old `utf8` can not store every character.
- The primary key orders the table on disk. A short, growing key is best. Random ids as text make every index larger.
- `decimal` for money. `datetime` in UTC. `timestamp` ends in 2038 in many versions.
- Keep strict mode on, so wrong values are refused instead of cut.
- Check rules are really enforced only from MySQL 8.0.16.

## Queries

- Combined index: "equals" columns first, then range or sort. It works only from the left side.
- Comparing a text column with a number ignores the index.
- Look at `explain`. `Using filesort` or `Using temporary` on many rows is a warning sign.
- `insert ... on duplicate key update` uses up id numbers. `replace` deletes the row first.

## Locks

The default level locks gaps between rows, so two transactions can block each other in surprising ways. Keep them short, touch rows in the same order, and repeat a transaction after a deadlock error (1213).

## Schema changes on a live system

Schema commands **can not be rolled back** and end the open transaction. One change per migration. Ask for the light way: `algorithm=instant` or `algorithm=inplace, lock=none`, which fails instead of silently locking. For large tables use `gh-ost` or `pt-online-schema-change`.

## Check

Try the change on a copy of realistic size, then look at `show create table`.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
