---
name: backend
description: How to build server code that stays correct: input checks, access, business rules, safe repeats, jobs, outside services and logging. Use for any server-side work, together with the pack for the language.
---

# Backend

## Before you start

Read a similar feature in the project and copy its structure. Check exact versions. Read the interface definition and the data model.

## Structure

Web layer: read and check input, call the rule, shape the answer. Rule layer: decisions, no web or database details. Data layer: reading and saving. Small projects can keep these in one folder, but not in one function.

## Input and access

- Check type, length, range and allowed values. Refuse unknown fields.
- On every request check: is this person logged in, may they do this, **and is this record theirs?** The last one is forgotten most.
- Take the user and their role from the session, never from the request body.
- Calculate prices and totals on the server.

## Correct when repeated or at the same time

- Networks fail after the work was done. Give each important action a unique key and return the first result when it comes again.
- "Check, then write" breaks when two requests arrive together. Use a unique rule, a lock or one atomic update in the database.
- Put changes that belong together in one transaction. Never call an outside service while it is open.
- To save data and send a message reliably, save both in one transaction and send the message afterwards.

## Outside services

Set a time limit on every call. Retry only what is safe to repeat, a few times, with growing random pauses. Decide what the user sees when it stays down. Check the signature of incoming messages.

## Background jobs

They run at least once, so make them safe to repeat. Limit attempts, keep failed ones where people can see them, and pass ids instead of whole records.

## Errors and logs

Expected problems (wrong input, not found) are answers, not crashes. Unexpected ones are logged with a request id and give the user a short, safe message. Never log passwords, tokens, card numbers or health data. Do not swallow errors.

## Time, money, text

Store time in UTC and keep the time zone when it matters. Use exact numbers for money. Treat all text as Unicode. Compare emails in one agreed form.

## Check

- [ ] Tests cover the rule, wrong input, no login, someone else's record and a failing outside service.
- [ ] The same request twice does the work once.
- [ ] Lists have a limit. No query runs inside a loop.
- [ ] Settings come from the environment, and the program stops at start with a clear message when one is missing.
