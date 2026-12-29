---
name: offline-web
description: How to make a website installable and useful without a connection: manifest, service worker, saved data, sending later and updates. Use for progressive web apps and work in places with bad network.
---

# Works offline

## Is it needed?

Ask: what must people do without a network? Only reading, or also entering? For heavy offline work, background jobs or Bluetooth an app from the store may be better. A wrong service worker can show an old site for weeks, so build it only for a reason.

## Installable

Manifest with name, `start_url`, `display: standalone`, colours, icons 192 and 512 plus a maskable one, and https. iPhones: added by hand through the share menu, no automatic question. Show a small explanation there. Since iOS 16.4 push works for added sites.

## Service worker

Use Workbox or the framework's plugin.

| What | Way |
|---|---|
| Files with a hash in the name | Saved for ever |
| Pages | Network first, saved copy when offline |
| Pictures | Saved copy, limited in number and age |
| Data | Network first, or saved copy with "from 10:05" |
| Login, payment, private answers of others | Never |

Rules: never save answers with an error, delete old caches at activation, clear private data at logout, keep a way to switch it off (a worker that removes itself).

## Update

New version found: "New version, reload" as a small message. Not in the middle of a form. The API must work with yesterday's page.

## Entering offline

1. Save in IndexedDB (a helper like Dexie or idb) with an id made on the device.
2. Show it with "waits for network".
3. Send in order when connected, with the id against duplicates. Background sync is missing on iPhones, so also send at the next opening.
4. **Conflict:** changed on both sides? The user decides the rule: last wins, by field, or ask. Never lose something silently.

The browser may delete data when space is low, on iPhones after some weeks without use. `navigator.storage.persist()` helps partly. So it is not a safe archive: say it.

## Check

Airplane mode from the first page and in the middle. "Connected" without real internet. Update with two tabs. Full storage. Logout. iPhone and Android, installed and in the browser.
