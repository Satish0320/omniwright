---
name: redis
description: Traps and good habits for Redis and Valkey: caching, locks, queues, memory and safety. Use when the project uses Redis.
---

# Redis

Official: https://redis.io/docs. Redis also publishes skills at https://github.com/redis/agent-skills

## Before using it

What happens when it is empty or gone? For saved copies the application must still work, only slower. If data must not be lost, use a real database, or set up persistence and copies on purpose.

## Habits

- Names with a pattern: `app:tenant:order:123`. A saved answer that depends on the user or tenant has that in its name.
- Every saved copy has an end time, slightly random so not all end together.
- When a much-used copy ends, only one request rebuilds it. The others wait or use the old one.
- Decide the memory limit and what is thrown out. Queues and sessions need `noeviction`, so keep them apart from saved copies.
- Never `KEYS` or `FLUSHALL` on a live system. Use `SCAN`.
- No giant keys. Reading or deleting one blocks everyone. Use `UNLINK`.
- Several steps that belong together: one command, `MULTI` or a short Lua script.
- Group many commands in a pipeline. Reuse connections.

## Locks

`SET key value NX PX 30000` with a random value, and delete only if the value is still yours (Lua script). The time can run out while you work, so the action itself must also be safe when done twice.

## Queues

Jobs run at least once. Safe to repeat, limited attempts, a place for failed jobs and an alert when the queue grows.

## Safety

Never open to the internet. Login with limited rights, encrypted connection, no personal data longer than needed.

## Always

Check the exact installed version first and read the official guide for **that** version. The project's own style wins over this page. Changing a version or adding a library is the user's decision.
