---
name: cloudflare
description: Traps and good habits for Cloudflare Workers, Pages, D1, KV, R2, Durable Objects and Queues. Use when the project runs on Cloudflare.
---

# Cloudflare

Official: https://developers.cloudflare.com. Limits and prices change, so look there. The account belongs to the user. `wrangler deploy` is a release: ask first.

## Workers are not Node servers

- Short run, limited processor time, about 128 MB memory. Many requests share one running copy: **never keep a person's data in a global variable.**
- Work after the answer only with `ctx.waitUntil(...)`. Without it, it is cut off.
- Every promise is awaited or given to `waitUntil`.
- Set a recent `compatibility_date`, and `nodejs_compat` when packages need Node. Not every package works. Changing the date can change behaviour: test.
- Large bodies as streams, not `await request.text()`.
- Secrets with `wrangler secret put`, for local work in `.dev.vars` (ignored by git). Not in `vars`.
- Types from `wrangler types`.

## Which store

| | Good for | Know |
|---|---|---|
| KV | Settings read often | Changes arrive everywhere after up to a minute or more. No counters, no locks |
| D1 | Small to middle database (SQLite) | Size limit for each database, one writer, `batch` for several steps, bind values |
| R2 | Files, no cost for going out | Private by default. Signed addresses |
| Durable Objects | One truth for one thing: room, counter, limit | One thread for each object. Many small objects, not one for all. WebSockets with hibernation |
| Queues | Background work | At least once, so repeatable |
| Hyperdrive | An own Postgres or MySQL elsewhere | Needed, or connections run out |

## In front of a site

- Cache rules: never save pages with login or `Set-Cookie`. Test with two people.
- "Always online", minifying or script loading can break a site: change one at a time.
- SSL mode **Full (strict)**. "Flexible" makes endless redirects and an open line to your server.
- The own server accepts only Cloudflare, or the protection can be walked around.
- Bot protection can block search engines, payment webhooks and AI readers: look at the events.

## Release

Environments in `wrangler` settings are separate: bindings are not inherited. `wrangler versions` for step by step release, `wrangler rollback` for the way back (data is not rolled back). D1 changes with migrations, first `--local`, then test, then live.

## Check

`wrangler dev`, tests with the Vitest pool for Workers, `wrangler tail` for real errors, limits page against real use.
