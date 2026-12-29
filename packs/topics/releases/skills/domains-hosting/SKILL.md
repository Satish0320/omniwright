---
name: domains-hosting
description: How to bring a website online: choosing hosting, domain, DNS, certificates, e-mail records, redirects, headers and moving from an old host. Use for the first launch and for changing providers.
---

# Domain, DNS and hosting

The user owns the domain and the accounts, in their own name, with a second login step. They buy, pay and enter passwords. You prepare exact values and check from outside.

## Hosting that fits

| Product | Fits |
|---|---|
| Pages without a server | Static hosting with CDN (Cloudflare, Netlify, Vercel, GitHub Pages) |
| Web app with a framework | Its platform, or a container platform |
| Always running, own rules, fixed cost | A server with a person who cares for updates and backups |
| WordPress | Managed WordPress |

Compare country of data, price when it grows, backups, support, and how to leave.

## DNS

| Record | For |
|---|---|
| A / AAAA | Name to address |
| CNAME | Name to another name. Not for the bare domain, use ALIAS or flattening there |
| MX, TXT (SPF, DKIM, DMARC) | E-mail. **Never delete these by accident when moving** |
| CAA | Who may make certificates |

Before a change: write down **all** current records. Lower the TTL to 300 seconds a day before. Changes are seen after the old TTL. Only one SPF record for each name.

## Launch list

1. https with automatic renewal. http and the second name (www or not) redirect with 301 in **one** step.
2. Old addresses redirect, see `omni-seo`.
3. `noindex` and password of the test site removed. Test data gone.
4. Headers: HSTS (short time first), `Content-Security-Policy` (first only reporting), `X-Content-Type-Options`, `Referrer-Policy`.
5. Own 404 and 500 pages, favicon, link preview, `robots.txt`, sitemap.
6. Forms and mails arrive. Payment in live mode tested by the user.
7. Backup made **and** restored once. Alarm from outside. Imprint, privacy, cookies as the user's law needs.
8. Way back written down.

## Moving to a new host

Build it completely there and test it with a temporary name. Database last, with the old site read only. Change DNS, keep the old one running for some days. E-mail often lives at the old host: check before cancelling anything.

Domain transfer to another company: unlock, code, takes days. Not shortly before the end date or a launch.

## Check

`dig` for each record from outside, certificate and its end date, all four forms (http, https, www, without), from a phone network.
