---
name: notifications
description: How to send the right message on the right way at the right time: in the app, push, e-mail, SMS and WhatsApp, with choices for people and no duplicates. Use for any notification.
---

# Notifications

## Plan first

A table for the user to approve:

| Event | Who | Way | When | Can be turned off |
|---|---|---|---|---|
| Order sent | Buyer | Push, else e-mail | At once | Yes |
| New comment | Author | In app, daily e-mail | Joined | Yes |
| Password changed | Owner | E-mail | At once | No |

Too many messages is the main reason people switch all of them off. Start with few.

## Build

1. The event is saved together with the change (outbox, see `omni-queues-events`). A worker sends. A click never waits for a mail server.
2. One row for each message: person, kind, way, state, key that prevents duplicates. Look at it before sending again.
3. Check just before sending: still true? Wanted? Quiet hours in the person's own time zone? Already seen in the app?
4. Join: "Mia and 4 others commented".
5. Try again with growing pauses. Remove addresses that the provider reports as dead.
6. Test systems may only send to a list of own addresses.

## Push

- **Web:** service worker, VAPID keys, only on https. On iPhones it works only after the site was added to the home screen (iOS 16.4 or newer). Say this to the user early.
- **Apps:** Firebase for Android, Apple's service for iOS. Tokens change: save each new one, delete dead ones, remove at logout.
- Ask for permission after a moment that shows the use. One "no" in the browser is nearly final.
- The lock screen is public: no private content. A tap opens the exact place, also after a new login.
- Delivery is not guaranteed. Important things are also in the app.

## SMS and WhatsApp

- SMS cost money for each part of 160 letters (70 with special letters). Registration of the sender is needed in many countries, India (DLT) and USA (10DLC) among them. Protect against robots that make you send thousands.
- WhatsApp Business: people must agree first. Starting a talk needs an approved template. Free text is possible for 24 hours after the person's last message. Since 1 October 2026 those replies cost money too. Prices and rules: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing

## Law

Advertising needs consent in most countries, and an easy way out. Do not hide advertising in service messages.

## Check

Twice the same event, turned off, another time zone, dead token, tap when logged out, no permission.
