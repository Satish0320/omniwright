---
name: rate-limits
description: How to protect sites, logins, forms and costly functions against overuse, bots and abuse, fairly for real people. Use for login, codes, search, AI functions, public forms and APIs.
---

# Limits against overuse

## Where first

Login, codes by SMS or mail (each one costs money), registration, forgotten password, AI functions, search, exports, uploads, public forms, coupon and gift codes.

## How

- **By what:** account or key when known. Address (IP) only as a second one, looser, because schools and mobile networks share one. IPv6: the /64 block.
- **Method:** token bucket or sliding window. Counting in fixed minutes lets double through at the border.
- **Store:** shared by all servers (Redis with one atomic step). In the memory of one server the limit is multiplied, and on serverless it is useless.
- **Store is down:** decide for each. Usually let through, but login and money: stop.
- Answer 429 with `Retry-After` and a friendly text. Limits by plan come from one place.
- Costly things: daily amount for each account **and** a total limit for the product, with an alarm. This prevents a large bill at night.

The real address behind a proxy: trust `X-Forwarded-For` only from your own proxy, from the right side. Otherwise everybody invents one.

## Layers

1. CDN or firewall: floods, known bots
2. App: by person and action
3. Database and queue: maximum of connections and time for each query

## Bots

Invisible field and minimum time for simple forms. Then a gentle check (Turnstile, hCaptcha) only when something is suspicious, checked on the server. Picture puzzles lock out people with disabilities. Good bots (search engines, payment webhooks, monitoring) must pass.

Card testing on payment pages: limits by card, account and address, provider's protection on.

## Do not hurt people

Whole offices behind one address, password manager that sends twice, screen readers, own tests. Measure how many real people are stopped. Start by only recording, look a few days, then stop them.

## Check

A small load test on your own test system with permission: limit holds with several servers, message is clear, others are not slowed, alarm comes.
