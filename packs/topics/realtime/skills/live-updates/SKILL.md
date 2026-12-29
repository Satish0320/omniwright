---
name: live-updates
description: How to show changes at once with polling, server-sent events or WebSockets, and stay correct after lost connections and with many servers. Use for live lists, status, counters, presence and shared editing.
---

# Live updates

## Choose the simplest

| Need | Use |
|---|---|
| New every half minute is fine | Polling, paused when the tab is hidden |
| Server tells, browser listens (status, feed, AI text) | Server-sent events. Normal HTTP, connects again by itself |
| Both sides talk often (chat, games, cursors) | WebSocket |
| Several people edit the same text | A proven library (Yjs, Automerge), never own code |

Hosting matters: many serverless platforms do not hold connections open. Then use a service (Ably, Pusher, Supabase Realtime, Cloudflare Durable Objects). Cost and place of data are the user's decision.

## The rule that prevents most bugs

**The connection is only a hint. The database is the truth.** Each message has a rising number. After a reconnect the browser says the last number it has, and loads what is missing. Without this, messages are lost each time someone enters a lift.

## Build

- Check login when connecting **and** the right for each channel. Rights can end while connected: close it then.
- WebSocket: check the `Origin`, limit size and rate of messages, check each message like a form.
- Tokens not in the address, because addresses land in logs. Use a cookie or a short ticket.
- Heartbeat about every 25 seconds, because proxies close silent connections. Reconnect with growing, random waiting, or all come back in the same second after a restart.
- Several servers need a shared channel (Redis, NATS, Postgres notify). Send **after** the database has saved.
- Send small changes or "please reload this", not whole lists. Join fast changes, at most a few per second.
- Behind nginx: no buffering for server-sent events.

## On the screen

Show when it is offline. Do not move what someone is reading: "3 new, show". Own actions appear at once, and are taken back with a message when the server refuses.

## Who is online

Expires by itself after about a minute without a heartbeat. Several tabs count once. People can hide it.

## Check

Two browsers. Cut the network for a minute, change data meanwhile, connect again. Restart the server. Laptop asleep. A person without rights. Number of connections after closing the tab.
