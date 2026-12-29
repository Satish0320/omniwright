---
name: email-sending
description: How to send e-mails that arrive and look right: domain setup, templates, bounces, unsubscribe and newsletters. Use for registration, receipts, reminders and newsletters.
---

# E-mails

Never send from the own web server. Use a provider (Resend, Postmark, SES, Brevo, Mailgun). The user decides and owns the account.

## Domain

1. Own part of the domain for sending: `mail.example.com`. Newsletters and important mails on different ones, so a bad newsletter does not hurt password mails.
2. SPF, DKIM and DMARC records. Start DMARC with `p=none` and reports, later stricter. The sender's visible domain must match. The user or their DNS owner adds the records.
3. An address people can answer to. Not no-reply.

Gmail, Yahoo and Microsoft refuse mail that misses this. Who sends more than about 5,000 a day to one of them also needs unsubscribe with one click (`List-Unsubscribe` and `List-Unsubscribe-Post` headers), done within two days, and less than 0.3 percent spam complaints, better under 0.1.

## Template

- Tables and inline styles, 600 pixels, or a tool that makes them (React Email, MJML). Outlook on Windows is the hard one.
- Plain text version too. Works without pictures, readable in dark mode.
- Subject says what it is. First line is not "View in browser".
- Full https links. Names and texts from people are escaped.
- Under about 100 KB, or Gmail cuts it.

## Contents

Login codes: short life, one use, say who asked and what to do if it was not you. The same answer whether the address exists or not. Links that change something ask again on the page, because scanners in companies open every link.

## Sending

Through a queue, with a key against duplicates. Receive bounces and complaints by webhook, check its signature, and stop sending to those addresses. Limits for each person and address, or your forms are used to flood others.

Newsletter: consent saved with time and text, confirmation by a click in the first mail, unsubscribe without login, slow start with a new domain.

## Check

Send to real Gmail, Outlook and Apple accounts. Look at "show original": SPF, DKIM, DMARC pass. Phone and dark mode. A wrong address. Never test with addresses of real customers.
