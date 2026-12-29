---
name: postgresql
description: Safe changes on a live PostgreSQL database, and cautions for the detailed Supabase guide. Use before any PostgreSQL schema, migration, index or query work.
---

# PostgreSQL

Official: https://www.postgresql.org/docs/current/

For detailed rules with SQL examples read skill `omni-supabase-postgres`. It is written by Supabase and works for any PostgreSQL. This page comes first and wins when they differ.

## On a live database

The examples in the detailed guide are written for new tables. On a table in use:

- **Index:** `create index concurrently`, outside a transaction. If it fails it leaves a broken index: drop it and try again.
- **Rule or foreign key:** add it `not valid`, then `validate constraint` in a second step.
- **Required column:** add a check `is not null` as `not valid`, validate it, then set `not null` (from version 12 this skips the long scan).
- **New column** with a fixed default is fast from version 11. A changing default such as `gen_random_uuid()` rewrites the table.
- Changing a column's type usually rewrites and locks the table. Add a new column and move over.
- Set `lock_timeout` (for example `'3s'`) in migrations, so a waiting change does not block everyone.
- Fill old rows in small groups, with a pause.

## Cautions for the detailed guide

- `alter system`, connection limits and timeouts change the whole server. Ask first. An idle limit can cut off connection pools.
- Session locks (`pg_advisory_lock`) do not work with a pooler in transaction mode. Use `pg_advisory_xact_lock`.
- `explain analyze` really runs the query. For changes wrap it in a transaction and roll back.
- For row security (RLS): a function used in a policy must be executable by the role that queries. Test each policy as that role, because table owners and superusers skip it.
- Built-in `uuidv7()` exists from version 18. Before that an extension or the application creates it.
- Functions such as `auth.uid()` exist only in Supabase.

## Check

Run the migration on a copy with realistic size, look at the locks it takes, and look at the plan of each new query.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
